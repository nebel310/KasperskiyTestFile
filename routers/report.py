from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.responses import StreamingResponse
from tasks import start_background_task, get_task_result
from models import TaskResponse, TaskStatusResponse
from config import Config




router = APIRouter(prefix="/public/report", tags=["report"])



@router.post("/export", response_model=TaskResponse)
async def export_report(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
):
    """
    Принимает текстовый файл, запускает фоновую обработку и возвращает task_id
    """
    content = await file.read()
    if len(content) > Config.MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail=f"File size exceeds limit of {Config.MAX_FILE_SIZE_MB} MB"
        )
    task_id = start_background_task(background_tasks, content)
    return TaskResponse(task_id=task_id)


@router.get("/result/{task_id}")
async def get_report_result(task_id: str):
    """
    Возвращает статус задачи. Если задача завершена, отдаёт готовый Excel-файл
    """
    task = get_task_result(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task["status"] == "completed":
        return StreamingResponse(
            iter([task["result_bytes"]]),
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": f"attachment; filename=report_{task_id}.xlsx"}
        )
    elif task["status"] == "failed":
        return TaskStatusResponse(task_id=task_id, status="failed", error=task["error"])
    else:
        return TaskStatusResponse(task_id=task_id, status=task["status"])