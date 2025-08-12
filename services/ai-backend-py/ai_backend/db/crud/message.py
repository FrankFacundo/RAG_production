import uuid
from datetime import datetime

from ai_backend.db.db import get_db_session
from ai_backend.models.message import Message


class MessageTransaction:
    def __init__(self) -> None:
        pass

    async def add_message(self, user_id, conversation_id, message_type, message):
        async_session = get_db_session()
        async with async_session() as session:
            message_id = str(uuid.uuid4())
            new_message = Message(
                id=message_id,
                user_id=user_id,
                conversation_id=conversation_id,
                message_type=message_type,
                message=message,
                timestamp_msg=datetime.now(),
            )
            session.add(new_message)
            await session.commit()
        return message_id
