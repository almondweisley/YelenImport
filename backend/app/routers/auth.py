from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies.auth import get_current_user
from app.dependencies.db import get_db
from app.schemas.user import Token, UserCreate, UserOut
from app.services import user_service


router = APIRouter()

@router.post("/register", response_model=UserOut, status_code=201)
def register(user: UserCreate, db=Depends(get_db)):
    "Register a new user"
    created = user_service.create_user(db, user.model_dump())
    if created is None:
        raise HTTPException(status_code=409, detail="Email already registered")
    return created


@router.post("/signin", response_model=Token)
def signin(form: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    "Sign in an existing user"
    user = user_service.authenticate(db, form.username, form.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Wrong email or password")
    return {"access_token": user_service.create_token(user["id"])}

@router.get("/me", response_model=UserOut)
def me(current_user=Depends(get_current_user)):
    "Show the signed-in user"
    return current_user

@router.post("/signout")
async def signout():
    "Sign out the current user"
    return {"message": "User signed out successfully!"}