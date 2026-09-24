# Chatwoot su VPS (vsys.host) + chat sul sito WordPress

## 0. Cosa serve
- Un **VPS** su vsys.host: Ubuntu 24.04, almeno **2 vCPU / 4 GB RAM / 40 GB disco**.
- Un sottodominio, es. `chat.aiedintorni.it`, con un **record DNS A** che punta all'IP del VPS
  (va creato dove gestisci il DNS del dominio, es. SiteGround > Domini > Zona DNS).

## 1. Esporta Chatwoot dal tuo computer (solo se vuoi portare le conversazioni)
Nel Terminale del Mac, dalla cartella dove c'è il `docker-compose` di Chatwoot:
```bash
bash /percorso/ipv/chatwoot/export-from-local.sh
```
Viene creato `chatwoot-backup.tar.gz`. Copialo sul VPS:
```bash
scp chatwoot-backup.tar.gz root@IP_DEL_VPS:/root/
```

## 2. Installa sul VPS
```bash
ssh root@IP_DEL_VPS
git clone -b claude/chatwoot-hosting-setup-2xzr0r https://github.com/daniemi1977/ipv.git
cd ipv/chatwoot
# con import dal computer:
bash install.sh chat.aiedintorni.it daniemi1977@gmail.com /root/chatwoot-backup.tar.gz
# oppure installazione pulita:
bash install.sh chat.aiedintorni.it daniemi1977@gmail.com
```
Lo script installa Docker, Nginx, SSL (Let's Encrypt), firewall, swap e backup notturno del database,
genera le password e avvia Chatwoot su `https://chat.aiedintorni.it`.

Poi compila i dati SMTP in `/opt/chatwoot/.env` (per le email ai clienti) e lancia:
```bash
cd /opt/chatwoot && docker compose up -d
```

## 3. Chat sul sito WordPress
1. In Chatwoot: Impostazioni > Inbox > Aggiungi > **Sito web**, copia il *Website Token*.
2. Comprimi `wordpress-plugin/` in zip, oppure carica `ipv-chatwoot-widget.php` in `wp-content/plugins/`.
3. Attiva **IPV Chatwoot Widget** e compila Impostazioni > Chatwoot (URL + token).

I clienti loggati su WordPress vengono riconosciuti in automatico (nome ed email).

## Comandi utili
```bash
cd /opt/chatwoot
docker compose ps                 # stato
docker compose logs -f rails      # log
docker compose pull && docker compose run --rm rails bundle exec rails db:migrate && docker compose up -d   # aggiornamento
```
