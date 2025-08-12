import logging


def setup_logger():
    logger_ai_llm = "ai_llm"
    logger = logging.getLogger("logger_ai_llm")
    logger.setLevel(logging.INFO)
    return logger


logger = setup_logger()
