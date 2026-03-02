import sys
from loguru import logger

def setup_logger(config):
    log_level = config.get('level', 'INFO')
    log_path = config.get('save_path', 'logs/app.log')
    
    logger.remove()
    logger.add(sys.stderr, level=log_level)
    logger.add(log_path, rotation="10 MB", level=log_level)
    
    print(f"Logger configured with level: {log_level}")
