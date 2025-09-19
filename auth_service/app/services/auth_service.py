from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.utils.hashing import hash_password, verify_password
from app.utils.jwt import create_access_token
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.utils.kafka_producer import publish_user_registered_event


def register_user(user: UserCreate, db: Session):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    publish_user_registered_event(new_user.id, new_user.email)
    
    return {"id": new_user.id, "email": new_user.email}

def login_user(user: UserLogin, db: Session):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": db_user.id})
    return {"access_token": token, "token_type": "bearer"}