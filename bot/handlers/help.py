from aiogram import Router, F
from aiogram.types import Message
from bot.keyboards.main_menu import get_main_menu
from bot.utils.messages import HELP_TEXT, CONTACT_TEXT

router = Router()

@router.message(F.text == "ℹ️ Kömək")
async def show_help(message: Message, **kwargs):
    """Kömək məlumatları."""
    await message.answer(HELP_TEXT, parse_mode="HTML", reply_markup=get_main_menu())

@router.message(F.text == "📞 Əlaqə")
async def show_contact(message: Message, **kwargs):
    """Əlaqə məlumatları."""
    await message.answer(CONTACT_TEXT, parse_mode="HTML", reply_markup=get_main_menu())
