import uuid
from datetime import datetime

from ai_backend.db.db import get_db_session
from ai_backend.models.conversation import Conversation


class ConversationTransaction:
    def __init__(self) -> None:
        pass

    async def add_conversation(self, user_id, conversation_id=None):
        if not conversation_id:
            conversation_id = str(uuid.uuid4())

        async_session = get_db_session()
        async with async_session() as session:
            new_conversation = Conversation(
                id=conversation_id,
                user_id=user_id,
                start_time=datetime.now(),
                end_time=datetime.now(),
            )
            session.add(new_conversation)
            await session.commit()
        return conversation_id
