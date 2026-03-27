import os
from dotenv import load_dotenv




load_dotenv()



class Config:
    """Настройки приложения из переменных окружения"""

    MAX_FILE_SIZE_MB: int = int(os.getenv("MAX_FILE_SIZE_MB", "100"))
    MAX_CONCURRENT_TASKS: int = int(os.getenv("MAX_CONCURRENT_TASKS", "3"))
    TASK_RESULT_TTL_SECONDS: int = int(os.getenv("TASK_RESULT_TTL_SECONDS", "300"))
    TEMP_DIR: str = os.getenv("TEMP_DIR", "/tmp/report_service")