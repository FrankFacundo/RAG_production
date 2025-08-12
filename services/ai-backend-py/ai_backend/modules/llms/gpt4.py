import json
import os
import uuid
from datetime import datetime
from typing import AsyncIterable

from ai_backend.modules.llms.base import LLM
from langchain_community.chat_models import ChatLiteLLM
from langchain_core.prompts import ChatPromptTemplate
from openai import OpenAI


class GPT4LLM(LLM):
    def __init__(self, model_name="gpt-4-turbo", temperature=0):
        self.client = OpenAI(
            api_key=os.environ.get("OPENAI_API_KEY"),
        )
        self.model_name = model_name
        self.temperature = temperature

    def generate_stream_old(self, prompt, max_length=8192):
        chat_completion = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "prompt"},
            ],
            model="gpt-3.5-turbo",
        )
        # return chat_completion.choices[0].message.content
        for chunk in chat_completion:
            yield chunk.choices[0].delta.content

    async def generate_stream(self, question) -> AsyncIterable:
        conversational_qa_chain = self.get_chain()
        response_tokens = []
        message_id = str(uuid.uuid4())
        timestamp = str(datetime.now())

        async for chunk in conversational_qa_chain.astream(
            {
                "question": question,
            },
        ):
            response_tokens.append(chunk.content)
            data = {
                "message": chunk.content,
                "message_id": message_id,
                "role": "assistant",
                "timestamp": timestamp,
            }
            yield f"data: {json.dumps(data)}"

    def get_chain(self):
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a helpful assistant.",
                ),
                ("human", "{question}"),
            ]
        )

        chain = prompt | ChatLiteLLM(model="gpt-4-turbo", max_tokens=4096)

        return chain
