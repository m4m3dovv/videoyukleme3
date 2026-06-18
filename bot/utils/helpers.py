import re
from datetime import datetime
from typing import Optional

PLATFORM_PATTERNS = {
    "youtube": [
        r"(?:https?://)?(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)[\w\-]+",
        r"(?:https?://)?(?:www\.)?youtube\.com/embed/[\w\-]+"
    ],
    "instagram": [
        r"(?:https?://)?(?:www\.)?instagram\.com/(?:p|reel|tv)/[\w\-]+",
        r"(?:https?://)?(?:www\.)?instagram\.com/reels/[\w\-]+"
    ],
    "pinterest": [
        r"(?:https?://)?(?:www\.)?pinterest\.(?:com|co\.uk|ca|fr|de|es|it|jp|ru|au|nz|at|ch|be|nl|se|dk|no|fi|pt|br|mx|ar|cl|co|pe|ve|in|id|ph|sg|my|th|tw|hk|kr|za)/pin/[\w\-]+",
        r"(?:https?://)?pin\.it/[\w\-]+"
    ],
    "facebook": [
        r"(?:https?://)?(?:www\.)?facebook\.com/(?:watch/?\?v=|video\.php\?v=|[\w\.]+/videos/)[\w\-]+",
        r"(?:https?://)?fb\.watch/[\w\-]+"
    ],
    "twitter": [
        r"(?:https?://)?(?:www\.)?(?:twitter|x)\.com/[\w]+/status/\d+"
    ]
}

def detect_platform(url: str) -> Optional[str]:
    """URL-dən platformanı müəyyən edir."""
    url = url.strip()
    for platform, patterns in PLATFORM_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, url, re.IGNORECASE):
                return platform
    return None

def is_valid_url(url: str) -> bool:
    """URL-in etibarlı olub olmadığını yoxlayır."""
    url_pattern = re.compile(
        r'^https?://'
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
        r'localhost|'
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
        r'(?::\d+)?'
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return bool(url_pattern.match(url.strip()))

def format_file_size(size_bytes: float) -> str:
    """Fayl ölçüsünü formatlar."""
    if size_bytes < 1024:
        return f"{size_bytes:.1f} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"

def format_duration(seconds: int) -> str:
    """Müddəti formatlar."""
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}d {secs}s"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours}s {minutes}d"

def format_datetime(dt: datetime) -> str:
    """Tarixi Azərbaycan formatında göstərir."""
    if dt is None:
        return "Məlum deyil"
    return dt.strftime("%d.%m.%Y %H:%M")

def get_platform_emoji(platform: str) -> str:
    """Platforma üçün emoji qaytarır."""
    emojis = {
        "youtube": "🎥",
        "instagram": "📸",
        "pinterest": "📌",
        "facebook": "👥",
        "twitter": "🐦"
    }
    return emojis.get(platform, "🎬")

def get_platform_name(platform: str) -> str:
    """Platforma adını Azərbaycan dilində qaytarır."""
    names = {
        "youtube": "YouTube",
        "instagram": "Instagram",
        "pinterest": "Pinterest",
        "facebook": "Facebook",
        "twitter": "X (Twitter)"
    }
    return names.get(platform, platform.capitalize())
