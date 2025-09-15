from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import get_password_hash

class UserCRUD:
    def get_user_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()

    def get_user_by_username(self, db: Session, username: str):
        return db.query(User).filter(User.username == username).first()

    def create_user(self, db: Session, email: str, username: str, password: str):
        hashed_password = get_password_hash(password)
        user = User(email=email, username=username, hashed_password=hashed_password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def get_user(self, db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    def update_user_password(self, db: Session, user: User, new_password: str):
        user.hashed_password = get_password_hash(new_password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

# Instantiate
user = UserCRUD()
