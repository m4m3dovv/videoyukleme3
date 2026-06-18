from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📥 Video Yüklə")],
            [KeyboardButton(text="📊 Hesabım"), KeyboardButton(text="ℹ️ Kömək")],
            [KeyboardButton(text="📞 Əlaqə")]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    return keyboard

def get_cancel_keyboard() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Ləğv et")]],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard

def get_back_keyboard() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🔙 Geri", callback_data="back_to_menu")]]
    )
    return keyboard
