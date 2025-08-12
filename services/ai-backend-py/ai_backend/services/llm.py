import logging
import os
from typing import AsyncGenerator

import httpx

logger = logging.getLogger("ai_backend")


API_KEY = os.getenv("AI__API_KEY")
IP_SERVER = os.getenv("AI__IP_SERVER")
PORT_LLM = os.getenv("AI__PORT_LLM")


class LLM:
    def __init__(self):
        self.address = IP_SERVER
        self.port = PORT_LLM
        self.endpoint = f"http://{self.address}:{self.port}/"
        self.headers = {"Authorization": API_KEY, "Content-type": "application/json"}
        return

    async def generate_streaming(self, prompt) -> AsyncGenerator[bytes, None]:
        try:
            httpx.get(self.endpoint)
        except Exception:
            logger.info(
                f"Connection refused from LLM service, please check the service: {self.endpoint}"
            )
        path = "generate"
        url = self.endpoint + path
        json_data = {"prompt": prompt, "stream": True, "max_tokens": 32768}

        client = httpx.AsyncClient()

        async with client.stream(
            "POST", url, headers=self.headers, json=json_data
        ) as response:
            async for jsonb_text in response.aiter_raw():
                yield jsonb_text
