"""CONTROLLERS – register, log in, and "who am I"."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.models import User
from app.controllers.dependencies import get_current_user
from app.schemas import Token, UserCredentials, UserPublic
from app.services import auth as auth_service

router = APIRouter(prefix="/api")


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register(data: UserCredentials):
    try:
        # Public registration always creates tenants. Agents are created
        # by an admin with:  uv run python -m app.create_agent <email> <password>
        return auth_service.register(data.email, data.password)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.post("/login", response_model=Token)
def login(data: UserCredentials):
    token = auth_service.login(data.email, data.password)
    if token is None:
        raise HTTPException(status_code=401, detail="Wrong email or password")
    return Token(access_token=token)


@router.get("/me", response_model=UserPublic)
def me(user: User = Depends(get_current_user)):
    return user
