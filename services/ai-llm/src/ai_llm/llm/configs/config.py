from ai_llm.llm.configs.mistral_config import MistralConfig
from ai_llm.llm.configs.mixtral_config import MixtralConfig

_CONFIG_REGISTRY = {"mistral": MistralConfig, "mixtral": MixtralConfig}


def get_config(model: str):
    config_class = _CONFIG_REGISTRY[model]
    return config_class
