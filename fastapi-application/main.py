import uvicorn
from fastapi import FastAPI

app = FastAPI()

if __name__ == '__main__':
    uvicorn.run(
        "main:app",
        reload=True,
        host=settings.run_config.host,
        port=settings.run_config.port,
    )