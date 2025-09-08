from sqlalchemy.orm import Session
from . import user as user_model, schemas, auth
from fastapi import HTTPException, status
import uuid

def get_user_by_email(db: Session, email: str):
    return db.query(user_model.User).filter(user_model.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    activation_code = str(uuid.uuid4())
    db_user = user_model.User(email=user.email, hashed_password=hashed_password, activation_code=activation_code)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user or not auth.verify_password(password, user.hashed_password):
        return False
    return user

def activate_user(db: Session, email: str, code: str):
    user = get_user_by_email(db, email)
    if not user or user.activation_code != code:
        raise HTTPException(status_code=400, detail="Invalid activation code")
    user.is_active = True
    user.activation_code = None
    db.commit()
    db.refresh(user)
    return user

def change_password(db: Session, user: user_model.User, old_password: str, new_password: str):
    if not auth.verify_password(old_password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect password")
    user.hashed_password = auth.get_password_hash(new_password)
    db.commit()
    db.refresh(user)
    return user
