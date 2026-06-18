from aiogram import Router, F
from aiogram.types import Message
from bot.keyboards.main_menu import get_main_menu
from bot.utils.messages import PROFILE_INFO
from bot.utils.helpers import format_datetime

router = Router()

@router.message(F.text == "📊 Hesabım")
async def show_profile(message: Message, db_user, **kwargs):
    """İstifadəçi profil məlumatları."""
    username = f"@{db_user.username}" if db_user.username else "Yoxdur"
    
    await message.answer(
        PROFILE_INFO.format(
            telegram_id=db_user.telegram_id,
            full_name=db_user.full_name,
            username=username,
            download_count=db_user.download_count,
            registered_at=format_datetime(db_user.registered_at),
            last_active=format_datetime(db_user.last_active)
        ),
        parse_mode="HTML",
        reply_markup=get_main_menu()
    )
