from fastapi import HTTPException, Depends, APIRouter
from mysite.database.models import User
from mysite.database.schema import UserOutSchema,UserInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


user_router = APIRouter(prefix="/user", tags=["User"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.post('/', response_model=UserOutSchema)
async def create_user(user: UserInputSchema, db: Session =Depends(get_db)):
    user_db = User(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.get('/', response_model=List[UserOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(User).all()

@user_router.get('/{user_id}', response_model=UserOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user =  db.query(User).filter(User.id==user_id).first()
    if not user:
        raise HTTPException(detail="User not found", status_code=400)
    return user