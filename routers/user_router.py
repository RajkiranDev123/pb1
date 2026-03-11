from fastapi import APIRouter
from schemas.user_schema import User
from services import user_service

router = APIRouter(prefix="/users")

@router.post("/")
def create(user: User):
    return user_service.create_user(user)

@router.get("/")
def read():
    return user_service.get_users()

@router.put("/{email}")
def update(email: str, user: User):
    return user_service.update_user(email, user)

@router.delete("/{email}")
def delete(email: str):
    return user_service.delete_user(email)