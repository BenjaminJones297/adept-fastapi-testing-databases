from typing_extensions import Literal
from pydantic import (
    Field,
    PostgresDsn,
)

from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    database_url: PostgresDsn = Field(
        env="DATABASE_URL",
        description="Database connection URL",
    )

    log_level: Literal['INFO', 'DEBUG', 'WARNING', 'ERROR', 'CRITICAL'] = Field(
        default="INFO",
        env="LOG_LEVEL",
        description="Logging level for the application",
    )