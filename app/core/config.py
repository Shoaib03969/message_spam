from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str

    APP_ENV: str

    DEBUG: bool

    BLOCK_THRESHOLD: int

    REVIEW_THRESHOLD: int

    MESSAGE_RATE_LIMIT: int

    DUPLICATE_LIMIT: int

    EMBEDDING_SIMILARITY_THRESHOLD: float

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()