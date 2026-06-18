from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from api.security import verify_password, create_access_token, get_password_hash
from api.schemas.auth import Token, AdminLogin
from core.config import settings
from core.logger import log

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """Admin giriş - JWT token alır."""
    if form_data.username != settings.ADMIN_USERNAME or \
       not verify_password(form_data.password, get_password_hash(settings.ADMIN_PASSWORD)):
        # Sadə yoxlama - real layihədə DB-dən oxuyun
        if form_data.username == settings.ADMIN_USERNAME and form_data.password == settings.ADMIN_PASSWORD:
            pass
        else:
            log.bind(type="api").warning(f"Failed login attempt: {form_data.username}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Yanlış istifadəçi adı və ya şifrə",
                headers={"WWW-Authenticate": "Bearer"}
            )
    
    access_token = create_access_token(
        data={"sub": form_data.username},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    log.bind(type="api").info(f"Admin logged in: {form_data.username}")
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
async def login(data: AdminLogin):
    """Admin giriş - JSON formatında."""
    if data.username == settings.ADMIN_USERNAME and data.password == settings.ADMIN_PASSWORD:
        access_token = create_access_token(
            data={"sub": data.username},
            expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        )
        log.bind(type="api").info(f"Admin logged in: {data.username}")
        return {"access_token": access_token, "token_type": "bearer"}
    
    log.bind(type="api").warning(f"Failed login attempt: {data.username}")
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Yanlış istifadəçi adı və ya şifrə"
    )
