from typing import AsyncGenerator

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import Response, StreamingResponse

from ai_backend.logger_config import logger
from ai_backend.modules.rag.rag import Rag

router = APIRouter()

rag = Rag()


@router.post("/generate")
async def handler_generate(request: Request) -> Response:
    try:
        request_dict = await request.json()
    except ValueError:
        logger.info("Decoding JSON has failed")
        raise HTTPException(status_code=400, detail="Invalid request body")

    prompt = request_dict.pop("question")
    # user_id = request_dict.pop("user_id")
    user_id = "970d4181-9506-44fe-ba53-36a6fffa244c"
    conversation_id = request_dict.get("conversation_id")

    if conversation_id is not None:
        request_dict.pop("conversation_id")
    else:
        conversation_id = await rag.get_conversation_id(user_id=user_id)

    final_prompt, context = await rag.create_qa_prompt(prompt, user_id, conversation_id)

    text_stream: AsyncGenerator[str, None] = rag.generate_stream(
        user_id=user_id,
        conversation_id=conversation_id,
        message=prompt,
        context=context,
        prompt=final_prompt,
    )

    return StreamingResponse(text_stream)
