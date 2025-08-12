from dataclasses import dataclass

from ai_llm.llm.configs.base_config import BaseConfig


@dataclass
class MixtralConfig(BaseConfig):
    size = "7*8B"
    quantization = "Q4"
    model_name = "mixtral"
    # model_path = os.path.join(
    #     BaseConfig.rootpath_models, model_name, size, quantization
    # )
    model_path = "casperhansen/mixtral-instruct-awq"
