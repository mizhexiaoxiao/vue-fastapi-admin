from fastapi import APIRouter

from app.controllers.city import city_controller
from app.schemas.base import Success

router = APIRouter()


@router.get("/list", summary="查看城市列表")
async def list_cities():
    cities = await city_controller.get_cities()
    return Success(data=cities)