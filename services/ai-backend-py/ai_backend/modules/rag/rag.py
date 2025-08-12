import logging

from ai_backend.modules.llms.factory_llm import LLMFactory
from ai_backend.modules.vdb.factory_vbd import VDBFactory

logger = logging.getLogger("ai_backend")


class Rag:
    def __init__(self):
        self.show_sources = False
        logger.info("Display Source Documents set to: %s", self.show_sources)
        logger.info("Rag initialized")

        self.vdb = VDBFactory().get_vdb("qdrant")
        self.llm = LLMFactory().get_llm("gpt4")

    async def get_conversation_id(self, user_id):
        return

    async def create_qa_prompt(self, prompt, user_id, conversation_id):
        return prompt, ""

    async def generate(self, user_id, conversation_id, message, context, prompt):
        print(
            user_id, conversation_id, message, context, prompt
        )  # will be used for saving into history database
        answer = await self.llm.generate(prompt)
        return answer

    async def generate_stream(self, user_id, conversation_id, message, context, prompt):
        print(
            user_id, conversation_id, message, context, prompt
        )  # will be used for saving into history database
        async for chunk in self.llm.generate_stream(prompt):
            yield chunk
