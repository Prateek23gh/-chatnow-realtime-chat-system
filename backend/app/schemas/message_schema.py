from pydantic import BaseModel


class MessageCreate(BaseModel):

    room_id: str

    sender: str

    message: str