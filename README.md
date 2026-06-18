# Telegram Video Downloader Bot 🎬

Bu layihə tam istehsalat səviyyəsində (production-ready) Telegram Video Yükləyici Botudur.
İstifadəçilər müxtəlif platformalardan video linkləri göndərərək həmin videoları birbaşa Telegram üzərindən yükləyə bilərlər.

## 🌟 Xüsusiyyətlər

* **Çoxlu Platforma Dəstəyi**: YouTube, Instagram (Reels/Video), Pinterest, Facebook, X (Twitter).
* **Azərbaycan Dilində İnterfeys**: Bütün mesajlar, menyular və düymələr Azərbaycan dilindədir.
* **Admin Panel**: FastAPI əsaslı tam işlək, JWT ilə qorunan idarəetmə paneli.
* **Statistika**: Günlük və platformalara görə yükləmə statistikası (APScheduler ilə avtomatik yenilənmə).
* **Təhlükəsizlik**: Redis əsaslı Rate Limit və Anti-Spam sistemi.
* **Verilənlər Bazası**: PostgreSQL və SQLAlchemy ORM ilə strukturlaşdırılmış məlumatlar.
* **Docker Dəstəyi**: Docker Compose ilə asan quraşdırma.
* **Avtomatik Backup**: Məlumatların avtomatik yedəklənməsi.

## 🛠 Texnologiyalar

* **Python 3.12+**
* **Aiogram 3.x** (Telegram Bot API)
* **FastAPI** (Admin Panel API)
* **PostgreSQL** & **SQLAlchemy** (Verilənlər Bazası)
* **Redis** (Cache & Rate Limiting)
* **yt-dlp** & **FFmpeg** (Video yükləmə və formatlama)
* **Docker** & **Docker Compose**

## 🚀 Quraşdırma

### Tələblər
* Docker və Docker Compose
* Telegram Bot Token (BotFather-dən alınmış)

### 1. Layihəni hazırlayın
```bash
# Konfiqurasiya faylını kopyalayın
cp .env.example .env

# .env faylını öz məlumatlarınıza uyğun redaktə edin
nano .env
```

### 2. Avtomatik Quraşdırma
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

Və ya əllə quraşdırma:
```bash
docker compose build
docker compose up -d
```

## 📊 Admin Panel

Admin panelə daxil olmaq üçün brauzerdə `http://SERVER_IP:8000` ünvanını açın.
Giriş məlumatları `.env` faylında təyin etdiyiniz `ADMIN_USERNAME` və `ADMIN_PASSWORD`-dur.

## 📁 Layihə Strukturu

* `/api` - FastAPI admin panel kodları
* `/bot` - Aiogram bot kodları
* `/core` - Əsas konfiqurasiya və logger
* `/db` - SQLAlchemy modelləri və repozitoriyalar
* `/scripts` - Quraşdırma və backup skriptləri

## 🛡 Backup Sistemi

Məlumat bazasını yedəkləmək üçün:
```bash
docker compose run --rm backup
```

Bərpa etmək üçün:
```bash
./scripts/restore.sh backups/backup_fayli.sql.gz
```

## 📝 Lisenziya

Bu layihə MIT lisenziyası altında yayılır.
