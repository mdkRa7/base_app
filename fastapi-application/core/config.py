from pydantic_settings import BaseSettings
from pydantic import BaseModel

class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class ApiConfig(BaseModel):
    prefix: str = "/start_pr"


class Settings(BaseSettings):
    run_config: RunConfig = RunConfig()
    api: ApiConfig = ApiConfig()


settings = Settings()