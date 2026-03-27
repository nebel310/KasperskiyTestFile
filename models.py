from pydantic import BaseModel




class TaskResponse(BaseModel):
    """Ответ на запрос создания отчёта."""
    task_id: str

class TaskStatusResponse(BaseModel):
    """Статус фоновой задачи."""
    task_id: str
    status: str  # "pending", "processing", "completed", "failed"
    error: str | None = None