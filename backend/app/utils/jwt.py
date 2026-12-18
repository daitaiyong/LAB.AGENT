from datetime import datetime, timedelta, timezone

import jwt
from app.config import settings


def create_access_token(user_id: int) -> str:
    """创建JWT token"""
    expire = datetime.now(timezone.utc) + timedelta(hours=settings.JWT_EXPIRE_HOURS)

    payload = {"user_id": user_id, "exp": expire, "iat": datetime.now(timezone.utc)}

    return jwt.encode(
        payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )


def decode_access_token(token: str) -> dict:
    """解析jwt token"""
    try:
        return jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
    except jwt.ExpiredSignatureError:
        raise ValueError("Token 已过期，请重新登录")
    except jwt.InvalidTokenError:
        raise ValueError("无效token")
