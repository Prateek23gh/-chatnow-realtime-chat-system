from fastapi import WebSocket


class ConnectionManager:

    def __init__(self):

        self.active_connections = {}


    async def connect(
        self,
        room_id: str,
        websocket: WebSocket
    ):

        await websocket.accept()

        if room_id not in self.active_connections:

            self.active_connections[room_id] = []

        self.active_connections[room_id].append(
            websocket
        )


    def disconnect(
        self,
        room_id: str,
        websocket: WebSocket
    ):

        self.active_connections[room_id].remove(
            websocket
        )


    async def send_personal_message(
        self,
        websocket: WebSocket,
        message: str
    ):

        await websocket.send_text(message)


    async def broadcast(
        self,
        room_id: str,
        message: str
    ):

        if room_id in self.active_connections:

            for connection in self.active_connections[room_id]:

                await connection.send_text(
                    message
                )


manager = ConnectionManager()