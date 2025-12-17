from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/luddite"
    DATA_DIR: str = "data"

    class Config:
        env_file = ".env"


settings = Settings()
