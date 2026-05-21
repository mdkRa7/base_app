import uvicorn
from api import router
import logging
from core.config import settings
from create_fasapi_app import create_app
from utils.templates import templates
from fastapi import Request
from views_for_templates import router as template_router

logging.basicConfig(
    level=settings.base_config_log.level_value,
    format=settings.base_config_log.log_format,
)

main_app = create_app(
    create_custom_static_urls=True,
)

main_app.include_router(
    router,
)

main_app.include_router(
    template_router
)

@main_app.get("/f")
def root():
    return {
        "message": "success",
        "event": "workers was reloading...",
        "asleep": "True",
    }

@main_app.get("/", name="start")
def templates_(
    requesst: Request,
):
    return templates.TemplateResponse(
        request=requesst,
        name="index.html",
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:main_app",
        reload=True,
        host=settings.run_config.host,
        port=settings.run_config.port,
    )
