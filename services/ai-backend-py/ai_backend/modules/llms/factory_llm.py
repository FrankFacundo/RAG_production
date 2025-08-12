from ai_backend.modules.llms.gpt4 import GPT4LLM
from ai_backend.modules.llms.vllm import LocalLLM


class LLMFactory:
    def get_llm(self, type, **kwargs):
        if type == "gpt4":
            return GPT4LLM(**kwargs)
        elif type == "local":
            return LocalLLM(**kwargs)
        else:
            raise ValueError("Unknown LLM type specified")


if __name__ == "__main__":
    # Example usage:
    factory = LLMFactory()
    llm = factory.get_llm("gpt4", temperature=0.5)
    print(llm.generate("Hello, world!"))

    local_llm = factory.get_llm(
        "local", model_path="/path/to/local/model", use_cuda=True
    )
    print(local_llm.generate("Hello, world!"))
