#!/usr/bin/env bash
# Da lanciare sul VPS (Ubuntu 22.04/24.04 o Debian 12) come root:
#   bash install.sh chat.tuodominio.it tua@email.it [chatwoot-backup.tar.gz]
set -euo pipefail
DOMAIN=${1:?"Uso: install.sh DOMINIO EMAIL [backup.tar.gz]"}
EMAIL=${2:?"Manca l'email per il certificato SSL"}
BACKUP=${3:-}
DIR=/opt/chatwoot
SRC=$(cd "$(dirname "$0")" && pwd)

echo "==> Pacchetti di sistema"
apt-get update -y
apt-get install -y ca-certificates curl nginx certbot python3-certbot-nginx ufw
command -v docker >/dev/null || curl -fsSL https://get.docker.com | sh

echo "==> Swap (Chatwoot richiede memoria)"
if ! swapon --show | grep -q .; then
  fallocate -l 2G /swapfile && chmod 600 /swapfile && mkswap /swapfile && swapon /swapfile
  echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

echo "==> Firewall"
ufw allow OpenSSH && ufw allow 'Nginx Full' && ufw --force enable

mkdir -p "$DIR/data"
cp "$SRC/docker-compose.yml" "$DIR/"
cd "$DIR"

if [ ! -f .env ]; then
  cp "$SRC/.env.example" .env
  sed -i "s|^FRONTEND_URL=.*|FRONTEND_URL=https://$DOMAIN|" .env
  sed -i "s|^SECRET_KEY_BASE=.*|SECRET_KEY_BASE=$(openssl rand -hex 64)|" .env
  sed -i "s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=$(openssl rand -hex 24)|" .env
  sed -i "s|^REDIS_PASSWORD=.*|REDIS_PASSWORD=$(openssl rand -hex 24)|" .env
  # docker compose non espande variabili dentro env_file: scrivo l'URL completo
  RP=$(grep ^REDIS_PASSWORD= .env | cut -d= -f2)
  sed -i "s|^REDIS_URL=.*|REDIS_URL=redis://:$RP@redis:6379|" .env
fi
set -a; . ./.env; set +a

echo "==> Avvio database"
docker compose pull
docker compose up -d postgres redis
until docker compose exec -T postgres pg_isready -U postgres >/dev/null 2>&1; do sleep 2; done

if [ -n "$BACKUP" ]; then
  echo "==> Import backup $BACKUP"
  TMP=$(mktemp -d); tar -xzf "$BACKUP" -C "$TMP"
  docker compose exec -T postgres dropdb -U postgres --if-exists chatwoot_production
  docker compose exec -T postgres createdb -U postgres chatwoot_production
  docker compose exec -T postgres pg_restore -U postgres -d chatwoot_production --no-owner --no-acl < "$TMP/chatwoot.dump" || true
  mkdir -p data/storage && cp -a "$TMP/storage/." data/storage/
  # Il vecchio SECRET_KEY_BASE serve a leggere i dati cifrati esistenti
  OLD=$(grep -s ^SECRET_KEY_BASE= "$TMP/old.env" | cut -d= -f2- || true)
  [ -n "$OLD" ] && sed -i "s|^SECRET_KEY_BASE=.*|SECRET_KEY_BASE=$OLD|" .env
  rm -rf "$TMP"
  docker compose run --rm rails bundle exec rails db:migrate
else
  docker compose run --rm rails bundle exec rails db:chatwoot_prepare
fi

echo "==> Avvio Chatwoot"
docker compose up -d

echo "==> Nginx + SSL"
cat > /etc/nginx/sites-available/chatwoot <<NGX
server {
  listen 80;
  server_name $DOMAIN;
  client_max_body_size 40M;
  location / {
    proxy_pass http://127.0.0.1:3000;
    proxy_http_version 1.1;
    proxy_set_header Upgrade \$http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host \$host;
    proxy_set_header X-Real-IP \$remote_addr;
    proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto \$scheme;
    proxy_read_timeout 300s;
  }
}
NGX
ln -sf /etc/nginx/sites-available/chatwoot /etc/nginx/sites-enabled/chatwoot
rm -f /etc/nginx/sites-enabled/default
nginx -t && systemctl reload nginx
certbot --nginx -d "$DOMAIN" -m "$EMAIL" --agree-tos --non-interactive --redirect

echo "==> Backup notturno del database"
cat > /etc/cron.daily/chatwoot-backup <<CRON
#!/bin/sh
mkdir -p $DIR/backups
cd $DIR && docker compose exec -T postgres pg_dump -U postgres -Fc chatwoot_production > $DIR/backups/chatwoot-\$(date +%F).dump
find $DIR/backups -name '*.dump' -mtime +14 -delete
CRON
chmod +x /etc/cron.daily/chatwoot-backup

echo
echo "Chatwoot pronto su https://$DOMAIN"
[ -z "$BACKUP" ] && echo "Apri il link e crea l'account amministratore."
echo "Ricorda di compilare i dati SMTP in $DIR/.env e poi: cd $DIR && docker compose up -d"
