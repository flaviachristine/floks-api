from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    model_config = SettingsConfigDict(env_file=".env")
    jwt_secret: str
    jwt_expire_minutes: int = 1440

settings = Settings()