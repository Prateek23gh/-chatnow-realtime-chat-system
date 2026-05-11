from fastapi import APIRouter

from app.services.message_service import (
    get_messages
)

router = APIRouter()


@router.get("/{room_id}")
async def fetch_messages(
    room_id: str,
    limit: int = 20,
    skip: int = 0
):

    messages = await get_messages(
        room_id,
        limit,
        skip
    )

    return {
        "messages": messages
    }