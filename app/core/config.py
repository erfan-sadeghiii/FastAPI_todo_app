from pydantic_settings import BaseSettings , SettingsConfigDict


class Setting(BaseSettings):
    SQL_ALCHEMY_DB_URL:str
    model_config = SettingsConfigDict(env_file=".env")
    JWT_SEC_KEY: str = "test"


Setting =Setting()