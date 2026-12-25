from fastapi import Depends, FastAPI, status, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.core.security import decode_access_token
from app.services.auth_service import is_token_revoked, get_user_by_id
from app.core.database import get_db
from sqlalchemy.orm import Session

bearer_scheme = HTTPBearer(auto_error=False)


def _unauthorized() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )



def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), db: Session = Depends(get_db)
):
    if credentials is None:
        raise _unauthorized()
    token = credentials.credentials


    decode_token = decode_access_token(token)
    if decode_token is None:
        raise _unauthorized()

    check_revoked_token = is_token_revoked(db, decode_token["jti"])
    if check_revoked_token:
        raise _unauthorized()


    try:
        user_id = int(decode_token["sub"])
    except ValueError:
        raise _unauthorized()


    user = get_user_by_id(db, user_id)
    if user is None:
        raise _unauthorized()

    return user


