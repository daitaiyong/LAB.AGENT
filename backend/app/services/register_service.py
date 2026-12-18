from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import RegisterRequest
from app.utils.password import hash_password
from app.common.exceptions import BusinessException


def register(db: Session, data: RegisterRequest) -> None:
    exists_user = db.query(User).filter(User.username == data.username).first()

    if exists_user:
        raise BusinessException(message="账号已存在")

    user_model = User(
        username=data.username,
        password=hash_password(data.password),
        name=data.name or data.username,
        role="student",
        status=1,
    )
    db.add(user_model)
    db.commit()
    db.refresh(user_model)
