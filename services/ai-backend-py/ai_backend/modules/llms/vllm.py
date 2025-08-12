from ai_backend.modules.llms.base import LLM


class LocalLLM(LLM):
    def __init__(self, model_path, use_cuda=False):
        self.model_path = model_path
        self.use_cuda = use_cuda

    def generate(self, prompt, max_length=50):
        print(
            f"Generating from local model at {self.model_path} using CUDA={self.use_cuda}..."
        )
        # Process the text generation locally. This is a placeholder function for local generation.
        # This is a simulated response.
        return (
            f"Simulated local model response to '{prompt}' with max_length={max_length}"
        )
