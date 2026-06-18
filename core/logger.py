import sys
from loguru import logger
import os

def setup_logger():
    # Remove default handler
    logger.remove()
    
    # Create logs directory if not exists
    os.makedirs("logs", exist_ok=True)
    
    # Console handler
    logger.add(sys.stdout, level="INFO", format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>")
    
    # File handlers
    logger.add("logs/bot.log", rotation="10 MB", retention="10 days", level="INFO", filter=lambda record: "bot" in record["extra"].get("type", ""))
    logger.add("logs/api.log", rotation="10 MB", retention="10 days", level="INFO", filter=lambda record: "api" in record["extra"].get("type", ""))
    logger.add("logs/errors.log", rotation="10 MB", retention="10 days", level="ERROR")
    logger.add("logs/downloads.log", rotation="10 MB", retention="10 days", level="INFO", filter=lambda record: "download" in record["extra"].get("type", ""))
    
    return logger

log = setup_logger()
