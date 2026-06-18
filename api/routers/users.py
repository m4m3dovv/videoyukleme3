from fastapi import APIRouter, Depends, HTTPException, status, Query
from api.security import get_current_admin
from api.schemas.user import UserResponse, UserListResponse, UserActionRequest
from db.base import async_session
from db.repositories.user_repo import UserRepository
from db.repositories.download_repo import DownloadRepository
from core.logger import log

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/", response_model=UserListResponse)
async def get_users(
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_admin: str = Depends(get_current_admin)
):
    """Bütün istifadəçiləri gətirir."""
    offset = (page - 1) * per_page
    async with async_session() as session:
        repo = UserRepository(session)
        users = await repo.get_all(limit=per_page, offset=offset)
        total = await repo.get_total_count()
    
    return UserListResponse(
        users=[UserResponse.model_validate(u) for u in users],
        total=total,
        page=page,
        per_page=per_page
    )

@router.get("/{telegram_id}", response_model=UserResponse)
async def get_user(
    telegram_id: int,
    current_admin: str = Depends(get_current_admin)
):
    """Konkret istifadəçini gətirir."""
    async with async_session() as session:
        repo = UserRepository(session)
        user = await repo.get_by_telegram_id(telegram_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="İstifadəçi tapılmadı")
    
    return UserResponse.model_validate(user)

@router.post("/{telegram_id}/block")
async def block_user(
    telegram_id: int,
    current_admin: str = Depends(get_current_admin)
):
    """İstifadəçini bloklar."""
    async with async_session() as session:
        repo = UserRepository(session)
        user = await repo.get_by_telegram_id(telegram_id)
        if not user:
            raise HTTPException(status_code=404, detail="İstifadəçi tapılmadı")
        await repo.block_user(telegram_id)
    
    log.bind(type="api").info(f"Admin {current_admin} blocked user {telegram_id}")
    return {"message": f"İstifadəçi {telegram_id} bloklandı", "success": True}

@router.post("/{telegram_id}/unblock")
async def unblock_user(
    telegram_id: int,
    current_admin: str = Depends(get_current_admin)
):
    """İstifadəçinin blokunu açır."""
    async with async_session() as session:
        repo = UserRepository(session)
        user = await repo.get_by_telegram_id(telegram_id)
        if not user:
            raise HTTPException(status_code=404, detail="İstifadəçi tapılmadı")
        await repo.unblock_user(telegram_id)
    
    log.bind(type="api").info(f"Admin {current_admin} unblocked user {telegram_id}")
    return {"message": f"İstifadəçi {telegram_id} aktiv edildi", "success": True}

@router.get("/{telegram_id}/downloads")
async def get_user_downloads(
    telegram_id: int,
    limit: int = Query(20, ge=1, le=100),
    current_admin: str = Depends(get_current_admin)
):
    """İstifadəçinin yükləmə tarixçəsini gətirir."""
    async with async_session() as session:
        user_repo = UserRepository(session)
        user = await user_repo.get_by_telegram_id(telegram_id)
        if not user:
            raise HTTPException(status_code=404, detail="İstifadəçi tapılmadı")
        
        download_repo = DownloadRepository(session)
        downloads = await download_repo.get_by_user(telegram_id, limit=limit)
    
    return {
        "telegram_id": telegram_id,
        "downloads": [
            {
                "id": d.id,
                "url": d.url,
                "platform": d.platform,
                "title": d.title,
                "file_size": d.file_size,
                "status": d.status,
                "created_at": d.created_at.isoformat() if d.created_at else None
            }
            for d in downloads
        ]
    }
