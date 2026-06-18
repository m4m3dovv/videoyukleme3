import os
import asyncio
import uuid
from typing import Dict, Any
import yt_dlp
from core.logger import log

DOWNLOAD_DIR = "/tmp/tg_video_downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

class VideoDownloader:
    """yt-dlp əsaslı video yükləyici - bütün platformaları dəstəkləyir."""

    def __init__(self):
        self.download_dir = DOWNLOAD_DIR

    def _get_ydl_opts(self, output_path: str, platform: str) -> dict:
        """yt-dlp parametrlərini qaytarır."""
        base_opts = {
            "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "outtmpl": output_path,
            "merge_output_format": "mp4",
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "max_filesize": 50 * 1024 * 1024,  # 50 MB
            "http_headers": {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
        }

        if platform == "youtube":
            base_opts["format"] = "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best[height<=720]"
        elif platform == "instagram":
            base_opts["format"] = "best[ext=mp4]/best"
        
        return base_opts

    async def download(self, url: str, platform: str) -> Dict[str, Any]:
        """Videonu asinxron şəkildə yükləyir."""
        file_id = str(uuid.uuid4())
        output_template = os.path.join(self.download_dir, f"{file_id}.%(ext)s")
        
        try:
            # yt-dlp-ni asinxron icra etmək üçün loop-dan istifadə edirik
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None, self._download_sync, url, platform, output_template, file_id
            )
            return result
        except Exception as e:
            log.error(f"Download exception: {e}")
            return {"success": False, "error": str(e)}

    def _download_sync(self, url: str, platform: str, output_template: str, file_id: str) -> Dict[str, Any]:
        """Sinxron yükləmə funksiyası."""
        opts = self._get_ydl_opts(output_template, platform)
        
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                if info is None:
                    return {"success": False, "error": "Video məlumatı alına bilmədi"}
                
                # Yüklənmiş faylı tap
                video_path = self._find_downloaded_file(file_id)
                if not video_path:
                    return {"success": False, "error": "Yüklənmiş fayl tapılmadı"}
                
                return {
                    "success": True,
                    "file_path": video_path,
                    "title": info.get("title", "Video"),
                    "duration": info.get("duration", 0),
                    "platform": platform
                }
        
        except Exception as e:
            log.error(f"yt-dlp error: {e}")
            return {"success": False, "error": str(e)}

    def _find_downloaded_file(self, file_id: str) -> str | None:
        """Yüklənmiş faylı tapır."""
        import glob
        files = glob.glob(os.path.join(self.download_dir, f"{file_id}.*"))
        if files:
            return files[0]
        return None
