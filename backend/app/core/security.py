from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from app.core.config import settings
import uuid

password_hash = PasswordHash.recommended()

def hash_password(plain: str) -> str:
    return password_hash.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)
    
def create_access_token(subject: str) -> str:
    id=str(uuid.uuid4())
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {"sub": subject, "exp": expire, "jti": id, "iat": datetime.now(timezone.utc)}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)

def decode_access_token(token):
    try:
        payload=jwt.decode(
            token,
            settings.secret_key,
            algorithms=settings.jwt_algorithm,
            options={"require": ["exp", "sub", "jti"]},
        )
        return (payload)
    except ExpiredSignatureError:
        return None
    except InvalidTokenError :
        return None

