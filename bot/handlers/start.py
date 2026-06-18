from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from bot.keyboards.main_menu import get_main_menu
from bot.utils.messages import WELCOME_NEW, WELCOME_BACK, REGISTRATION_SUCCESS, UNKNOWN_COMMAND
from bot.utils.helpers import format_datetime
from core.logger import log

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, db_user, is_new_user: bool, **kwargs):
    """Start əmri işləyicisi."""
    name = message.from_user.first_name or message.from_user.full_name or "İstifadəçi"
    
    if is_new_user:
        username = f"@{message.from_user.username}" if message.from_user.username else "Yoxdur"
        await message.answer(
            WELCOME_NEW.format(name=name),
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )
        await message.answer(
            REGISTRATION_SUCCESS.format(
                username=username,
                date=format_datetime(db_user.registered_at)
            ),
            parse_mode="HTML"
        )
        log.bind(type="bot").info(f"New user registered: {message.from_user.id} ({message.from_user.username})")
    else:
        await message.answer(
            WELCOME_BACK.format(name=name),
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )

@router.message(F.text == "❌ Ləğv et")
async def cancel_action(message: Message, **kwargs):
    """Ləğv et düyməsi."""
    from bot.utils.messages import CANCELLED
    await message.answer(CANCELLED, reply_markup=get_main_menu())
