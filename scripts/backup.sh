#!/bin/sh
# PostgreSQL Backup Skripti

BACKUP_DIR="/backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="${BACKUP_DIR}/backup_${TIMESTAMP}.sql"
RETENTION_DAYS=7

echo "🔄 Backup başladılır: ${TIMESTAMP}"

# Backup yarat
PGPASSWORD="${POSTGRES_PASSWORD}" pg_dump \
    -h "${POSTGRES_HOST:-db}" \
    -U "${POSTGRES_USER:-postgres}" \
    -d "${POSTGRES_DB:-tg_video_bot}" \
    --no-password \
    > "${BACKUP_FILE}"

if [ $? -eq 0 ]; then
    # Sıxışdır
    gzip "${BACKUP_FILE}"
    echo "✅ Backup uğurla yaradıldı: ${BACKUP_FILE}.gz"
    
    # Köhnə backupları sil
    find "${BACKUP_DIR}" -name "backup_*.sql.gz" -mtime +${RETENTION_DAYS} -delete
    echo "🗑️ ${RETENTION_DAYS} gündən köhnə backuplar silindi"
else
    echo "❌ Backup xətası!"
    exit 1
fi
