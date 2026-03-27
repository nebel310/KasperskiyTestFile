import asyncio
from config import Config




task_semaphore = asyncio.Semaphore(Config.MAX_CONCURRENT_TASKS)