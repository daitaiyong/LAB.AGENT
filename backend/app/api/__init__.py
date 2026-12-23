from fastapi import APIRouter
from app.api.user import router as user_router
from app.api.auth import router as auth_router
from app.api.file import router as file_router
from app.api.lab import router as lab_router
from app.api.equipment import router as equipment_router
from app.api.reservation import router as reservation_router
from app.api.ai import router as ai_router

router = APIRouter(prefix="/api")

router.include_router(auth_router)
router.include_router(user_router)
router.include_router(file_router)
router.include_router(lab_router)
router.include_router(equipment_router)
router.include_router(reservation_router)
router.include_router(ai_router)
