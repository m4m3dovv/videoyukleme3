#!/bin/bash
# PostgreSQL Bərpa Skripti

if [ -z "$1" ]; then
    echo "İstifadə: ./restore.sh <backup_file.sql.gz>"
    exit 1
fi

BACKUP_FILE="$1"

if [ ! -f "${BACKUP_FILE}" ]; then
    echo "❌ Fayl tapılmadı: ${BACKUP_FILE}"
    exit 1
fi

echo "⚠️  DİQQƏT: Bu əməliyyat mövcud verilənləri silir!"
read -p "Davam etmək istəyirsiniz? (bəli/xeyr): " confirm

if [ "$confirm" != "bəli" ]; then
    echo "❌ Ləğv edildi"
    exit 0
fi

echo "🔄 Bərpa başladılır..."

# Sıxışdırılmış faylı aç
gunzip -c "${BACKUP_FILE}" | PGPASSWORD="${POSTGRES_PASSWORD}" psql \
    -h "${POSTGRES_HOST:-localhost}" \
    -U "${POSTGRES_USER:-postgres}" \
    -d "${POSTGRES_DB:-tg_video_bot}"

if [ $? -eq 0 ]; then
    echo "✅ Bərpa uğurla tamamlandı!"
else
    echo "❌ Bərpa xətası!"
    exit 1
fi
