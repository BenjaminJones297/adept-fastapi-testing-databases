from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from typing import Generator


# TODO: this is problematic because it will have to be different
# when you run in tests, development and production
SQLALCHEMY_DATABASE_URL = "postgresql://localhost/users_service_dev"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def create_tables() -> None:
    # This function can be used to create the database tables
    # if they do not exist. It is useful for development and testing.
    Base.metadata.create_all(bind=engine)


def create_database_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
