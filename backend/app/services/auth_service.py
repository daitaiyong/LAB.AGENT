from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import LoginRequest, LoginResponse, RegisterRequest
from app.utils.jwt import create_access_token
from app.utils.password import verify_password
from app.common.exceptions import BusinessException
from app.common.response import Response
from app.schemas.user import UserResponse


def login(db: Session, data: LoginRequest):
    user = db.query(User).filter(User.username == data.username).first()

    if not user or not verify_password(data.password, user.password):
        raise BusinessException(message="账号错误或账号密码错误")
    if user.status != 1:
        raise BusinessException(message="账号已被禁用")
    token = create_access_token(user.id)
    return Response.success(
        data=LoginResponse(token=token, user=UserResponse.model_validate(user))
    )
