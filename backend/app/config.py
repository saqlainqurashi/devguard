from pydantic_settings import BaseSettings, SettingsConfigDict


class settings(BaseSettings):
    APP_NAME: str = "devguard"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    
    OPENAI_API_KEY: str = "your_api_key_here"
    OPENAI_MODEL: str = "gpt-6-luna"

    WORKSPACE_ROOT: str = "workspace/sample_projects"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = settings()
