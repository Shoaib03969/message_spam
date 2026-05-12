from loguru import logger


logger.add(
    "spam_system.log",
    rotation="10 MB",
    retention="10 days",
    level="INFO"
)