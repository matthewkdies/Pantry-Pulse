from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Core App Config
    API_V1_STR: str = "/api/v1"

    # Database (SQLite for dev, PostgreSQL in prod)
    SQLALCHEMY_DATABASE_URL: str = "sqlite:///./inventory.db"  # Default

    # Integration Flags (currently disabled)
    ENABLE_MEALIE_INTEGRATION: bool = False
    MEALIE_API_BASE_URL: str = ""
    MEALIE_API_KEY: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
