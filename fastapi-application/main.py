import uvicorn
from fastapi import FastAPI
from api import router as api_router
from core.config import settings

app = FastAPI()
app.include_router(
    api_router,
    prefix=settings.api.prefix,
)

if __name__ == '__main__':
    uvicorn.run(
        "main:app",
        reload=True,
        host=settings.run_config.host,
        port=settings.run_config.port,
    )