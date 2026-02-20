from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import CreateUser, UpdateUser

user_router = APIRouter(tags=["user"], prefix="/user")

@user_router.get('/')
def get_user(db = Depends(get_db)):
    return db.execute(select(User)).scalars().all()


@user_router.post('/')
def add_user(data: CreateUser, db = Depends(get_db)):
    new_user = User(
        name = data.name,
        email = data.email,
        number = data.number,
        is_active = data.is_active,
    )
    db.add(new_user)
    db.commit()
    return "User has added successfully"


@user_router.put('/')
def edit_user(user_id: int, data: UpdateUser, db = Depends(get_db)):
    user = db.execute(select(User).where(User.id == user_id)).scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.name = data.name
    user.email = data.email
    user.number = data.number
    db.commit()
    db.refresh(user)
    return user


@user_router.delete('/')
def delete_user(user_id: int, db = Depends(get_db)):
    user = db.execute(select(User).where(User.id == user_id)).scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = False
    db.commit()
    return {'message': 'User deleted ...'}

