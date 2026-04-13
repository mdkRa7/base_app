from pydantic import (
    BaseModel,
    PostgresDsn,
)


from pydantic_settings import BaseSettings, SettingsConfigDict


class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class ApiConfig(BaseModel):
    prefix: str = "/start_pr"


class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_prefix="API_CONFIG__",
        env_nested_delimiter="__"
    )

    run_config: RunConfig = RunConfig()
    api: ApiConfig = ApiConfig()
    db: DatabaseConfig



settings = Settings()
print(settings.db.url)
print(settings.db.echo)