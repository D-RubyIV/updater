from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    UPDATER_ZIP_FILE_NAME: str = "umain.zip"
    PARENT_APP_EXECUTABLE: str = "main.exe"
    IGNORE_IF_EXISTS: str = "python3.dll,python311.dll"

    class Config:
        env_file = ".update"

settings = Settings()