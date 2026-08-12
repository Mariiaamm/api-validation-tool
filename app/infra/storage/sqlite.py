import sqlite3
from pathlib import Path

from app.core.logging.logging import get_logger

logger = get_logger(__name__)

class SQLiteDatabase:
    def __init__(self, db_path: str = "data/api_validation.db"):
        self.db_path = Path(db_path)

    def connect(self) -> sqlite3.Connection:
        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info(
            f"Connecting to SQLite database: {self.db_path}"
        )

        return sqlite3.connect(self.db_path)

    def initialize(self) -> None:
        with self.connect() as connection: 
            connection.execute(
                 """
                CREATE TABLE IF NOT EXISTS test_reports (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    test_id TEXT NOT NULL,
                    test_name TEXT NOT NULL,
                    status TEXT NOT NULL,
                    execution_time_ms INTEGER NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS validation_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    report_id INTEGER NOT NULL,
                    validation TEXT NOT NULL,
                    passed BOOLEAN NOT NULL,
                    message TEXT,
                    FOREIGN KEY (report_id)
                        REFERENCES test_reports(id)
                )
                """
            )

            logger.info("SQLite database initialized successfully")
