import json

from app.db.redis import redis_client


async def publish_message(
    room_id: str,
    message: dict
):

    await redis_client.publish(
        room_id,
        json.dumps(message)
    )