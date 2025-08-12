class LLM:
    def generate(self, prompt, max_length=4096):
        raise NotImplementedError(
            "This is a base class method and should be implemented by subclasses."
        )
