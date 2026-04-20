from fastapi import APIRouter

from app.controllers.catalogos.cargo_controller import router as cargo_router


router = APIRouter()

router.include_router(cargo_router, prefix="/api/cargos", tags=["Cargos"])
