import logging
from core.config import settings
from faststream import FastStream
from core.fs_broker import broker
from .users import router as user_router



app = FastStream(
    broker,
)

broker.include_router(
    user_router
)

@app.after_startup
async def configure_logger() -> None:
    logging.basicConfig(
        format=settings.faststeam_config.nats_format,
        datefmt=settings.base_config_log.date_format,
        level=settings.base_config_log.level_value,
    )



