from typing import Any

from taskiq_aio_pika import AioPikaBroker
from .config import settings
from taskiq import TaskiqEvents
import taskiq_fastapi

import logging


broker = AioPikaBroker(
    url=str(settings.taskiq.url)
)

taskiq_fastapi.init(broker, "main:main_app")
log = logging.getLogger(__name__)

def set_logging():
    logging.basicConfig(
        level=settings.base_config_log.level_value,
        format=settings.taskiq.worker_format,
        datefmt=settings.base_config_log.date_format,
        force=True,
    )
    log.info("Sheet")

@broker.on_event(TaskiqEvents.WORKER_STARTUP)
async def set_logging_only_for_worker(state: Any):
    set_logging()
    log.info("We got state: %s", state)