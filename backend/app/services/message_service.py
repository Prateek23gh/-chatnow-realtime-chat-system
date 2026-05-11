from datetime import datetime

from app.db.database import db


async def save_message(
    room_id: str,
    sender: str,
    message: str
):

    message_data = {
        "room_id": room_id,
        "sender": sender,
        "message": message,
        "status":"sent",
        "timestamp": datetime.utcnow()
    }

    result=await db.messages.insert_one(
        message_data
    )
    message_data["_id"]=str(result.inserted_id)

    return message_data


async def get_messages(
    room_id: str,
    limit: int = 20,
    skip: int = 0
):

    cursor = db.messages.find(
        {"room_id": room_id}
    ).sort(
        "timestamp",
        -1
    ).skip(skip).limit(limit)

    messages = []

    async for message in cursor:

        message["_id"] = str(
            message["_id"]
        )

        messages.append(message)

    return messages

from bson import ObjectId


async def mark_message_seen(
    message_id: str
):

    await db.messages.update_one(
        {
            "_id": ObjectId(message_id)
        },
        {
            "$set": {
                "status": "seen"
            }
        }
    )