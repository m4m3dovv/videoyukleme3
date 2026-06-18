import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.base import async_session
from db.models.user import User
from db.models.download import Download
from datetime import datetime, timedelta
import random

async def generate_test_data():
    """Test məlumatları yaradır."""
    print("Test məlumatları yaradılır...")
    
    async with async_session() as session:
        # 50 istifadəçi yarat
        users = []
        for i in range(1, 51):
            user = User(
                telegram_id=100000000 + i,
                username=f"testuser_{i}",
                full_name=f"Test İstifadəçi {i}",
                registered_at=datetime.utcnow() - timedelta(days=random.randint(1, 30)),
                download_count=random.randint(0, 20)
            )
            session.add(user)
            users.append(user)
        
        await session.commit()
        print(f"✅ 50 istifadəçi yaradıldı")
        
        # Hər istifadəçi üçün yükləmələr yarat
        platforms = ["youtube", "instagram", "pinterest", "facebook", "twitter"]
        statuses = ["success", "success", "success", "failed"]
        
        download_count = 0
        for user in users:
            for _ in range(user.download_count):
                platform = random.choice(platforms)
                status = random.choice(statuses)
                created_at = user.registered_at + timedelta(days=random.randint(0, 30))
                
                if created_at > datetime.utcnow():
                    created_at = datetime.utcnow()
                
                download = Download(
                    user_id=user.id,
                    telegram_id=user.telegram_id,
                    url=f"https://{platform}.com/test_video_{random.randint(1000, 9999)}",
                    platform=platform,
                    status=status,
                    title=f"Test Video {platform.capitalize()}" if status == "success" else None,
                    file_size=random.uniform(1.0, 45.0) * 1024 * 1024 if status == "success" else None,
                    created_at=created_at,
                    completed_at=created_at + timedelta(seconds=random.randint(5, 60)) if status != "pending" else None,
                    error_message="Test xətası" if status == "failed" else None
                )
                session.add(download)
                download_count += 1
        
        await session.commit()
        print(f"✅ {download_count} yükləmə qeydi yaradıldı")

if __name__ == "__main__":
    asyncio.run(generate_test_data())
