from pydantic_settings import BaseSettings
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


class DBSettings(BaseSettings):
    DB_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi_orm"

    @staticmethod
    def get_session() -> Session:
        engine = create_engine(DBSettings().DB_URL)
        return Session(engine)
