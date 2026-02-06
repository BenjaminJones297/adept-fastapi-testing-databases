from contextlib import contextmanager
from dotenv import load_dotenv
import pytest
from sqlalchemy import text
from app.core.database import Base, create_database_session
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent / ".env.test", override=True)


@pytest.fixture(autouse=True, scope="function")
def clear_database():
    """Truncate all tables between tests using the declared Base metadata."""
    with contextmanager(create_database_session)() as session:
        # Disable foreign key checks (optional, depends on your DB)
        session.execute(text("SET session_replication_role = 'replica';"))

        for table in reversed(Base.metadata.sorted_tables):
            session.execute(table.delete())

        # Re-enable foreign key checks
        session.execute(text("SET session_replication_role = 'origin';"))

        session.commit()