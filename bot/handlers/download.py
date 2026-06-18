import os
import asyncio
from aiogram import Router, F, Bot
from aiogram.types import Message, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from bot.keyboards.main_menu import get_main_menu, get_cancel_keyboard
from bot.utils.messages import (
    SEND_LINK, CHECKING_LINK, DOWNLOADING_VIDEO, PROCESSING_VIDEO, SENDING_VIDEO,
    DOWNLOAD_SUCCESS, INVALID_LINK, VIDEO_NOT_FOUND, VIDEO_TOO_LARGE, DOWNLOAD_ERROR, SERVER_ERROR
)
from bot.utils.helpers import (
    detect_platform, is_valid_url, format_file_size, get_platform_emoji, get_platform_name
)
from bot.services.downloader import VideoDownloader
from db.base import async_session
from db.repositories.user_repo import UserRepository
from db.repositories.download_repo import DownloadRepository
from core.logger import log

router = Router()

class DownloadStates(StatesGroup):
    waiting_for_link = State()

MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

@router.message(F.text == "📥 Video Yüklə")
async def start_download(message: Message, state: FSMContext, **kwargs):
    """Video yükləmə prosesini başladır."""
    await state.set_state(DownloadStates.waiting_for_link)
    await message.answer(SEND_LINK, parse_mode="HTML", reply_markup=get_cancel_keyboard())

@router.message(DownloadStates.waiting_for_link, F.text)
async def process_link(message: Message, state: FSMContext, bot: Bot, db_user, **kwargs):
    """Video linkini emal edir."""
    url = message.text.strip()
    
    # Ləğv et
    if url == "❌ Ləğv et":
        await state.clear()
        from bot.utils.messages import CANCELLED
        await message.answer(CANCELLED, reply_markup=get_main_menu())
        return
    
    # Link yoxlaması
    status_msg = await message.answer(CHECKING_LINK, parse_mode="HTML")
    
    if not is_valid_url(url):
        await state.clear()
        await status_msg.edit_text(INVALID_LINK, parse_mode="HTML")
        await message.answer("Yenidən cəhd edin:", reply_markup=get_main_menu())
        return
    
    platform = detect_platform(url)
    if not platform:
        await state.clear()
        await status_msg.edit_text(INVALID_LINK, parse_mode="HTML")
        await message.answer("Yenidən cəhd edin:", reply_markup=get_main_menu())
        return
    
    await state.clear()
    
    # Download qeydini yarat
    async with async_session() as session:
        download_repo = DownloadRepository(session)
        user_repo = UserRepository(session)
        download = await download_repo.create(
            user_id=db_user.id,
            telegram_id=message.from_user.id,
            url=url,
            platform=platform
        )
        download_id = download.id
    
    log.bind(type="download").info(f"Download started: user={message.from_user.id} platform={platform} url={url}")
    
    # Video yüklə
    await status_msg.edit_text(DOWNLOADING_VIDEO, parse_mode="HTML")
    
    downloader = VideoDownloader()
    try:
        result = await downloader.download(url, platform)
        
        if not result["success"]:
            error = result.get("error", "Naməlum xəta")
            async with async_session() as session:
                download_repo = DownloadRepository(session)
                await download_repo.update_status(download_id, "failed", error_message=error)
            
            if "not found" in error.lower() or "deleted" in error.lower() or "private" in error.lower():
                await status_msg.edit_text(VIDEO_NOT_FOUND, parse_mode="HTML")
            else:
                await status_msg.edit_text(DOWNLOAD_ERROR.format(error=error[:200]), parse_mode="HTML")
            await message.answer("Yenidən cəhd edin:", reply_markup=get_main_menu())
            return
        
        video_path = result["file_path"]
        title = result.get("title", "Video")
        file_size = os.path.getsize(video_path)
        duration = result.get("duration", 0)
        
        # Fayl ölçüsü yoxlaması
        if file_size > MAX_FILE_SIZE:
            os.remove(video_path)
            async with async_session() as session:
                download_repo = DownloadRepository(session)
                await download_repo.update_status(download_id, "failed", error_message="File too large")
            await status_msg.edit_text(VIDEO_TOO_LARGE, parse_mode="HTML")
            await message.answer("Yenidən cəhd edin:", reply_markup=get_main_menu())
            return
        
        # Video göndər
        await status_msg.edit_text(SENDING_VIDEO, parse_mode="HTML")
        
        platform_emoji = get_platform_emoji(platform)
        platform_name = get_platform_name(platform)
        caption = f"{platform_emoji} <b>{title[:100]}</b>\n\n📦 Ölçü: {format_file_size(file_size)}"
        
        video_file = FSInputFile(video_path)
        await bot.send_video(
            chat_id=message.chat.id,
            video=video_file,
            caption=caption,
            parse_mode="HTML",
            supports_streaming=True
        )
        
        # Uğurlu yükləmə
        await status_msg.edit_text(
            DOWNLOAD_SUCCESS.format(
                platform=platform_name,
                title=title[:100],
                size=format_file_size(file_size)
            ),
            parse_mode="HTML"
        )
        await message.answer("Başqa video yükləmək üçün:", reply_markup=get_main_menu())
        
        # DB yenilə
        async with async_session() as session:
            download_repo = DownloadRepository(session)
            user_repo = UserRepository(session)
            await download_repo.update_status(
                download_id, "success",
                title=title[:512],
                file_size=file_size,
                duration=duration
            )
            await user_repo.increment_download_count(message.from_user.id)
        
        log.bind(type="download").info(f"Download success: user={message.from_user.id} platform={platform} size={file_size}")
        
        # Faylı sil
        if os.path.exists(video_path):
            os.remove(video_path)
    
    except Exception as e:
        log.error(f"Download error: {e}")
        async with async_session() as session:
            download_repo = DownloadRepository(session)
            await download_repo.update_status(download_id, "failed", error_message=str(e)[:500])
        await status_msg.edit_text(SERVER_ERROR, parse_mode="HTML")
        await message.answer("Yenidən cəhd edin:", reply_markup=get_main_menu())
        
        # Faylı sil (varsa)
        try:
            if 'video_path' in locals() and os.path.exists(video_path):
                os.remove(video_path)
        except:
            pass

@router.message(F.text & ~F.text.startswith("/"))
async def handle_unknown_text(message: Message, state: FSMContext, **kwargs):
    """Naməlum mətn mesajları."""
    current_state = await state.get_state()
    if current_state is None:
        from bot.utils.messages import UNKNOWN_COMMAND
        await message.answer(UNKNOWN_COMMAND, parse_mode="HTML", reply_markup=get_main_menu())
