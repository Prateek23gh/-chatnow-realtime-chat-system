from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

import asyncio
import json

from app.services.message_service import (
    save_message,
    mark_message_seen
)
from app.services.rate_limiter import (
    is_rate_limited
)
from app.services.presence_service import (
    set_user_online,
    set_user_offline
)

from app.websocket.connection_manager import (
    manager
)

from app.services.message_service import (
    save_message
)

from app.services.pubsub_service import (
    publish_message
)

from app.db.redis import redis_client

from app.core.dependencies import (
    verify_token
)

router = APIRouter()


@router.websocket("/ws/{room_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    room_id: str
):

    token = websocket.query_params.get(
        "token"
    )

    if not token:

        await websocket.close(
            code=1008
        )

        return

    try:

        current_user = verify_token(
            token
        )
    
    except:

        await websocket.close(
            code=1008
        )

        return
   
    await set_user_online(
    current_user
    )
    await manager.connect(
        room_id,
        websocket
    )

    pubsub = redis_client.pubsub()

    await pubsub.subscribe(room_id)

    async def redis_listener():

        while True:

            message = await pubsub.get_message(
                ignore_subscribe_messages=True
            )

            if message:

                await manager.broadcast(
                    room_id,
                    message["data"]
                )

            await asyncio.sleep(0.01)

    listener_task = asyncio.create_task(
        redis_listener()
    )

    try:

        while True:

            data = await websocket.receive_text()

            parsed_data = json.loads(data)

            event_type = parsed_data.get("type")

            # CHAT MESSAGE
            if event_type == "chat":

                limited = await is_rate_limited(
        current_user
    )

                if limited:

                    await websocket.send_text(
                    json.dumps({
                        "type": "error",
                        "message": "Rate limit exceeded"
                    })
                )

                    continue
                
                message_text=parsed_data["message"]

                await save_message(
                    room_id,
                    current_user,
                    message_text
            )

                message_payload = {
                    "type": "chat",
                    "room_id": room_id,
                    "sender": current_user,
                    "message": message_text
            }

                await publish_message(
                    room_id,
                    message_payload
            )

        # TYPING EVENT
            elif event_type == "typing":
                

                typing_payload = {
                    "type": "typing",
                    "sender": current_user
            }

                await publish_message(
                    room_id,
                    typing_payload
            )

            elif event_type == "seen":

                message_id = parsed_data["message_id"]

                await mark_message_seen(
                    message_id
                )

                seen_payload = {
                    "type": "seen",
                    "message_id": message_id,
                    "seen_by": current_user
                }

                await publish_message(
                    room_id,
                    seen_payload
                )


    except WebSocketDisconnect:

        print(f"{current_user} disconnected")

    finally:

        manager.disconnect(
            room_id,
            websocket
        )

        await set_user_offline(
            current_user
        )

        listener_task.cancel()