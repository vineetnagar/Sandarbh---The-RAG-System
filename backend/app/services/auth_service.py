from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User


class EmailAlreadyRegisteredError(Exception):
    pass


def get_user_by_email(db: Session, email: str):
    query = select(User).where(User.email == email.lower())
    return db.execute(query).scalar_one_or_none()


def create_user(db: Session, name: str, email: str, password: str):
    email = email.lower()

    if get_user_by_email(db, email) is not None:
        raise EmailAlreadyRegisteredError()

    new_user = User(
        name=name,
        email=email,
        password_hash=hash_password(password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)

    if user is None:
        return None
    if not verify_password(password, user.password_hash):
        return None

    return user