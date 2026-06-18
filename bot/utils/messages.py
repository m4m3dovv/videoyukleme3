"""
Bütün bot mesajları Azərbaycan dilindədir.
"""

WELCOME_NEW = """
👋 Xoş gəldiniz, {name}!

Mən <b>Video Yükləyici Bot</b>-am. 🎬

Aşağıdakı platformalardan video yükləyə bilərsiniz:
• 🎥 YouTube
• 📸 Instagram (Reels & Video)
• 📌 Pinterest Video
• 👥 Facebook Video
• 🐦 X (Twitter) Video

Başlamaq üçün aşağıdakı menyudan istifadə edin 👇
"""

WELCOME_BACK = """
👋 Xoş gəldiniz, {name}!

Menyudan seçim edin 👇
"""

REGISTRATION_SUCCESS = """
✅ Qeydiyyat uğurla tamamlandı!

İstifadəçi adınız: <b>{username}</b>
Qeydiyyat tarixi: <b>{date}</b>

İndi video yükləməyə başlaya bilərsiniz! 🎬
"""

SEND_LINK = """
📥 <b>Video Yükləmə</b>

Zəhmət olmasa video linkini göndərin.

Dəstəklənən platformalar:
• 🎥 YouTube
• 📸 Instagram (Reels & Video)
• 📌 Pinterest Video
• 👥 Facebook Video
• 🐦 X (Twitter) Video

❌ Ləğv etmək üçün düyməni basın.
"""

CHECKING_LINK = "🔎 Link yoxlanılır..."
DOWNLOADING_VIDEO = "📥 Video yüklənir..."
PROCESSING_VIDEO = "⚙️ Emal edilir..."
SENDING_VIDEO = "📤 Göndərilir..."

DOWNLOAD_SUCCESS = """
✅ Video uğurla göndərildi!

📌 Platform: <b>{platform}</b>
📝 Başlıq: <b>{title}</b>
📦 Ölçü: <b>{size}</b>
"""

PROFILE_INFO = """
👤 <b>Profil Məlumatları</b>

🆔 Telegram ID: <code>{telegram_id}</code>
👤 Ad Soyad: <b>{full_name}</b>
🔗 İstifadəçi adı: <b>{username}</b>
📥 Yüklənmiş videolar: <b>{download_count}</b>
📅 Qeydiyyat tarixi: <b>{registered_at}</b>
🕐 Son aktivlik: <b>{last_active}</b>
"""

HELP_TEXT = """
ℹ️ <b>Kömək</b>

<b>Necə istifadə etmək olar?</b>

1️⃣ <b>📥 Video Yüklə</b> düyməsini basın
2️⃣ Video linkini göndərin
3️⃣ Bot videonu endirəcək və sizə göndərəcək

<b>Dəstəklənən platformalar:</b>
• 🎥 YouTube
• 📸 Instagram (Reels & Video)
• 📌 Pinterest Video
• 👥 Facebook Video
• 🐦 X (Twitter) Video

<b>Məhdudiyyətlər:</b>
• Maksimum fayl ölçüsü: 50 MB
• Format: MP4

<b>Problemlər:</b>
Əgər video yüklənmirsə, linkin düzgün olduğundan əmin olun.
"""

CONTACT_TEXT = """
📞 <b>Əlaqə</b>

Hər hansı bir problem və ya sualınız varsa, bizimlə əlaqə saxlayın:

👨‍💻 Texniki dəstək: @support_username
📧 Email: support@example.com
"""

INVALID_LINK = """
❌ <b>Səhv link!</b>

Göndərdiyiniz link dəstəklənmir.

Zəhmət olmasa aşağıdakı platformalardan birinin linkini göndərin:
• YouTube
• Instagram
• Pinterest
• Facebook
• X (Twitter)
"""

VIDEO_NOT_FOUND = """
❌ <b>Video tapılmadı!</b>

Video silinmiş və ya əlçatan deyil.
Zəhmət olmasa başqa link sınayın.
"""

VIDEO_TOO_LARGE = """
❌ <b>Fayl çox böyükdür!</b>

Video ölçüsü 50 MB-dan böyükdür.
Telegram bu ölçüdə fayl göndərməyə icazə vermir.
"""

DOWNLOAD_ERROR = """
❌ <b>Yükləmə xətası!</b>

Video yüklənərkən xəta baş verdi.
Zəhmət olmasa bir az sonra yenidən cəhd edin.

Xəta: <code>{error}</code>
"""

SERVER_ERROR = """
❌ <b>Server xətası!</b>

Hazırda texniki problem var. 
Zəhmət olmasa bir az sonra yenidən cəhd edin.
"""

RATE_LIMIT_ERROR = """
⏳ <b>Çox tez-tez sorğu!</b>

Zəhmət olmasa {seconds} saniyə gözləyin.
"""

BLOCKED_USER = """
🚫 <b>Hesabınız bloklanıb!</b>

Hesabınız admin tərəfindən bloklanıb.
Ətraflı məlumat üçün dəstək ilə əlaqə saxlayın.
"""

CANCELLED = "❌ Əməliyyat ləğv edildi."

UNKNOWN_COMMAND = """
❓ Bu əmri tanımıram.

Zəhmət olmasa aşağıdakı menyudan istifadə edin 👇
"""
