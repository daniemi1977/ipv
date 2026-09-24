#!/usr/bin/env bash
# Da lanciare sul COMPUTER dove gira ora Chatwoot (Docker).
# Crea chatwoot-backup.tar.gz con database, allegati e .env.
set -euo pipefail
cd "${1:-.}"   # cartella che contiene il docker-compose di Chatwoot locale
PG=$(docker compose ps -q postgres)
RAILS=$(docker compose ps -q rails)
[ -n "$PG" ] || { echo "Container postgres non trovato: lancia lo script dalla cartella di Chatwoot"; exit 1; }
DB=$(docker exec "$RAILS" printenv POSTGRES_DATABASE 2>/dev/null || echo chatwoot_production)
PGUSER=$(docker exec "$RAILS" printenv POSTGRES_USERNAME 2>/dev/null || echo postgres)
OUT=$(mktemp -d)
echo "Esporto database $DB..."
docker exec "$PG" pg_dump -U "$PGUSER" -Fc "$DB" > "$OUT/chatwoot.dump"
echo "Esporto allegati..."
docker cp "$RAILS:/app/storage" "$OUT/storage"
[ -f .env ] && cp .env "$OUT/old.env"
tar -czf chatwoot-backup.tar.gz -C "$OUT" .
rm -rf "$OUT"
echo "Fatto: $(pwd)/chatwoot-backup.tar.gz"
