#!/bin/bash
# Telegram Video Downloader Bot - Avtomatik Quraşdırma Skripti

set -e

echo "🚀 Telegram Video Downloader Bot quraşdırılır..."
echo "================================================"

# Rənglər
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Docker yoxla
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker tapılmadı! Zəhmət olmasa Docker quraşdırın.${NC}"
    exit 1
fi

if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo -e "${RED}❌ Docker Compose tapılmadı!${NC}"
    exit 1
fi

# .env faylı yoxla
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env faylı tapılmadı. .env.example-dən kopyalanır...${NC}"
    cp .env.example .env
    echo -e "${YELLOW}⚠️  Zəhmət olmasa .env faylını düzənləyin!${NC}"
    echo "   nano .env"
    exit 1
fi

# BOT_TOKEN yoxla
source .env
if [ -z "$BOT_TOKEN" ] || [ "$BOT_TOKEN" = "your_bot_token_here" ]; then
    echo -e "${RED}❌ BOT_TOKEN təyin edilməyib! .env faylını düzənləyin.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Konfiqurasiya yoxlandı${NC}"

# Qovluqlar yarat
mkdir -p logs backups

# Docker image-ləri yarat
echo "🔨 Docker image-ləri yaradılır..."
docker compose build --no-cache

# Servislər başlat
echo "🚀 Servislər başladılır..."
docker compose up -d db redis

echo "⏳ Verilənlər bazası hazır olana qədər gözlənilir..."
sleep 10

# Bot və API başlat
docker compose up -d bot api

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}✅ Bot uğurla quraşdırıldı!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo "📊 Admin Panel: http://localhost:8000"
echo "📚 API Docs:    http://localhost:8000/api/docs"
echo ""
echo "Logları izləmək üçün:"
echo "  docker compose logs -f bot"
echo ""
echo "Servislər:"
docker compose ps
