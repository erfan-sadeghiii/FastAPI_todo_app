from pydantic_settings import BaseSettings , SettingsConfigDict


class Setting(BaseSettings):
    SQL_ALCHEMY_DB_URL:str
    model_config = SettingsConfigDict(env_file=".env")
    JWT_SEC_KEY: str = "test"
    REDIS_URL :str

    MAIL_USERNAME:str =""
    MAIL_PASSWORD:str =""
    MAIL_FROM:str ="no-reply@gmail.com"
    MAIL_PORT:int =25
    MAIL_SERVER:str ="smtp4dev"
    MAIL_FROM_NAME:str ="Admin"
    MAIL_STARTTLS:bool =False
    MAIL_SSL_TLS:bool =False
    USE_CREDENTIALS:bool =False

    CELERY_BROKER_URL : str = "redis://redis:6379/3"
    CELERY_BACKEND_URL : str = "redis://redis:6379/3"


Setting =Setting()