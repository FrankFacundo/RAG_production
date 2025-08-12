import logging


def setup_logging(log_level):
    logger_ai_backend = logging.getLogger("ai_backend")
    logger_ai_backend.setLevel(log_level)
    logger_ai_backend.addHandler(logging.StreamHandler())
    return logger_ai_backend


logger = setup_logging(logging.INFO)
