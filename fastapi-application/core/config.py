import logging
from typing import Literal

from pydantic import (
    BaseModel,
    PostgresDsn,
    AmqpDsn,
    NatsDsn,
)

from pydantic_settings import BaseSettings, SettingsConfigDict


class RunConfig(BaseModel):
    host: str = "127.0.0.1"
    port: int = 8000


class GunicornRunConfig(BaseModel):
    # host: str = "127.0.0.1"
    # port: int = 5

    host: str = "0.0.0.0"
    port: int = 56
    workers: int = 1
    timeout: int = 900


class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10

    naming_convention: dict[str, str] = {
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_N_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }


class ApiV1Prefix(BaseModel):
    prefix: str = "/v1"
    auth: str = "/auth"
    users: str = "/users"
    messages: str = "/messages"
    service: str = "/service"


class ApiWebhooks(BaseModel):
    prefix: str = "/webhook"


class ApiPrefix(BaseModel):
    prefix: str = "/api"
    v1: ApiV1Prefix = ApiV1Prefix()
    webhooks: ApiWebhooks = ApiWebhooks()

    @property
    def bearer_token_url(self):
        parts = (self.prefix, self.v1.prefix, self.v1.auth, "/login")
        token = "".join(parts).removeprefix("/")
        return token


# class ApiConfig(BaseModel):
#     prefix: str = "/start_pr"


class AccessToken(BaseModel):
    lifetime_seconds: int = 3600
    reset_password_token_secret: str
    verification_token_secret: str


LOG_DEFAULT_FORMAT = (
    "[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"
)

LOG_WORKER_FORMAT = "[%(asctime)s.%(msecs)03d][%(processName)s] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"


class LoggingBaseConfig(BaseModel):
    log_level: Literal[
        "debug",
        "info",
        "warning",
        "error",
        "critical",
    ] = "info"
    log_format: str = LOG_DEFAULT_FORMAT
    date_format: str = "%Y-%m-%d %H:%M:%S"


    @property
    def level_value(self):
        return logging.getLevelNamesMapping()[self.log_level.upper()]


class LoggingGuniSettings(BaseModel):
    log_level: Literal[
        "debug",
        "info",
        "warning",
        "error",
        "critical",
    ] = "info"
    log_format: str = LOG_DEFAULT_FORMAT


class TaskiqConfig(BaseModel):
    # url: AmqpDsn = "amqp://guest:guest@rabbitmq:5672"
    url: AmqpDsn
    worker_format: str = LOG_WORKER_FORMAT


class FastSteamConfig(BaseModel):
    nats_url: NatsDsn
    nats_format: str = LOG_DEFAULT_FORMAT


class MailDevConfig(BaseModel):
    host: str = "localhost"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_prefix="API_CONFIG__",
        env_nested_delimiter="__",
    )

    run_config: RunConfig = RunConfig()
    # api: ApiConfig = ApiConfig()
    db: DatabaseConfig
    api_prefix: ApiPrefix = ApiPrefix()
    access_token: AccessToken
    base_config_log: LoggingBaseConfig = LoggingBaseConfig()
    gunicorn: GunicornRunConfig = GunicornRunConfig()
    guni_logger: LoggingGuniSettings = LoggingGuniSettings()
    taskiq: TaskiqConfig
    mail_dev: MailDevConfig = MailDevConfig()
    faststeam_config: FastSteamConfig

settings = Settings()
