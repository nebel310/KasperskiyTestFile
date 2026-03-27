import uvicorn
from fastapi import FastAPI
from routers import report

app = FastAPI(title="Report Service")
app.include_router(report.router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)