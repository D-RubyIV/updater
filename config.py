from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    UPDATE_DOWNLOAD_URL: str = "http://localhost:8080"

    class Config:
        env_file = ".env.update"

settings = Settings()