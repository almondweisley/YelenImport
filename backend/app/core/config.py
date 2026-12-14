from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Yelen Import API"
    DATABASE_URL: str
    SECRET_KEY: str
    DEBUG: bool = False

    class Config:
        env_file = ".env"

settings = Settings()