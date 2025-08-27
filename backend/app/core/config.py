from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Delivre App"
    DATABASE_URL: str
    API_V1_STR: str = "/api/v1"

    # JWT Settings
    SECRET_KEY: str = "a_very_secret_key_that_should_be_in_env"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8 # 8 days

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

settings = Settings()
