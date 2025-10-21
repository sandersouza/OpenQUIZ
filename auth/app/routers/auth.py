from fastapi import APIRouter, Depends, HTTPException, status, Response, Request
from datetime import datetime
from ..services.auth_service import AuthService
from ..models.schemas import UserCreate, UserLogin, UserResponse
from ..dependencies import get_auth_service
from ..settings import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_create: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    user_id = await auth_service.register_user(
        username=user_create.username,
        email=user_create.email,
        password=user_create.password
    )

    return UserResponse(
        id=user_id,
        username=user_create.username,
        email=user_create.email,
        created_at=str(datetime.utcnow())
    )

@router.post("/login")
async def login(
    login_data: UserLogin,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service)
):
    session_token, user_id = await auth_service.login_user(login_data.username, login_data.password)

    response.set_cookie(
        key=settings.cookie_name,
        value=session_token,
        httponly=True,
        secure=settings.cookie_secure,
        max_age=settings.session_expire_minutes * 60,
        samesite="lax"
    )

    return {"message": "Logged in successfully"}

@router.get("/profile", response_model=UserResponse)
async def get_current_user(
    request: Request,
    auth_service: AuthService = Depends(get_auth_service)
):
    session_token = request.cookies.get("session_token")
    user = await auth_service.get_current_user(session_token)

    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return UserResponse(
        id=str(user["_id"]),
        username=user["username"],
        email=user["email"],
        created_at=str(user["created_at"])
    )

@router.post("/logout")
async def logout(
    request: Request,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service)
):
    session_token = request.cookies.get("session_token")
    await auth_service.logout_user(session_token)
    response.delete_cookie("session_token")
    return {"message": "Logged out"}
