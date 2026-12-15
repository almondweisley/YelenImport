from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Yelen Import API"
    MONGODB_URL: str
    MONGODB_DB_NAME: str = "yelen_import"
    SECRET_KEY: str
    DEBUG: bool = False

    class Config:
        env_file = ".env"

settings = Settings()