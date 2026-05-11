from fastapi import APIRouter

from app.services.presence_service import (
    get_online_users
)

router = APIRouter()


@router.get("/online-users")
async def online_users():

    users = await get_online_users()

    return {
        "online_users": users
    }