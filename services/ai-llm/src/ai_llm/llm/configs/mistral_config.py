import os
from dataclasses import dataclass

from ai_llm.llm.configs.base_config import BaseConfig


@dataclass
class MistralConfig(BaseConfig):
    size = "7B"
    quantization = "FULL"
    model_name = "mistral"
    # model_path = os.path.join(
    #     BaseConfig.rootpath_models, model_name, size, quantization
    # )
    model_path = "mistralai/Mistral-7B-Instruct-v0.2"
