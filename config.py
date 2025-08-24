from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    UPDATE_DOWNLOAD_URL: str = "http://localhost:8080"
    PARENT_APP_EXECUTABLE: str = "main.exe"
    IGNORE_IF_EXISTS: str = ""

    class Config:
        env_file = ".env.update"

settings = Settings()