from dataclasses import dataclass

from ai_llm.constants import DEVICE_TYPE, EXECUTION_ENVIRONMENT


@dataclass
class BaseConfig:
    print(EXECUTION_ENVIRONMENT)
    if EXECUTION_ENVIRONMENT == "docker":
        rootpath_models: str = "/app/models"
    elif EXECUTION_ENVIRONMENT == "dev":
        rootpath_models: str = "/my_local_path"

    device_type = DEVICE_TYPE
