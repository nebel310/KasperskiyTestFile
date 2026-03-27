import asyncio
import uuid
import os
from typing import Dict, Any
from fastapi import BackgroundTasks
from dependencies import task_semaphore
from services.stats import collect_statistics
from services.excel import generate_excel
from utils.file_reader import read_lines_chunked
from config import Config




tasks_store: Dict[str, Dict[str, Any]] = {}


def create_task_result(task_id: str):
    """Инициализирует запись о задаче в хранилище"""
    tasks_store[task_id] = {"status": "pending", "error": None, "result_bytes": None}


def update_task_result(task_id: str, status: str, result_bytes: bytes | None = None, error: str | None = None):
    """Обновляет статус и результат задачи"""
    tasks_store[task_id] = {
        "status": status,
        "error": error,
        "result_bytes": result_bytes,
    }


async def cleanup_expired_tasks():
    """Удаляет задачи с истекшим TTL (заглушка для простоты)"""
    pass


async def process_file(task_id: str, file_content: bytes):
    """
    Фоновая задача: обрабатывает файл, собирает статистику и генерирует Excel
    """
    async with task_semaphore:
        try:
            update_task_result(task_id, "processing")
            temp_file_path = os.path.join(Config.TEMP_DIR, task_id)
            os.makedirs(Config.TEMP_DIR, exist_ok=True)
            with open(temp_file_path, "wb") as f:
                f.write(file_content)

            with open(temp_file_path, "rb") as f:
                lines = read_lines_chunked(f)
                stats = await collect_statistics(lines)

            excel_bytes = generate_excel(stats)
            update_task_result(task_id, "completed", result_bytes=excel_bytes)

        except Exception as e:
            update_task_result(task_id, "failed", error=str(e))
        finally:
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)


def start_background_task(background_tasks: BackgroundTasks, file_content: bytes) -> str:
    """Запускает фоновую обработку файла и возвращает task_id"""
    task_id = str(uuid.uuid4())
    create_task_result(task_id)
    background_tasks.add_task(process_file, task_id, file_content)
    return task_id


def get_task_result(task_id: str) -> Dict[str, Any] | None:
    """Возвращает информацию о задаче по её идентификатору"""
    return tasks_store.get(task_id)