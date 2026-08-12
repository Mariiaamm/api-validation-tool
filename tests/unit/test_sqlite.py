from app.infra.storage.sqlite import SQLiteDatabase

def test_database_connection(tmp_path):
    db_path = tmp_path / "test.db"
    database = SQLiteDatabase(str(db_path))
    connection = database.connect()

    assert connection is not None
    connection.close()

def test_database_file_created(tmp_path):
    db_path = tmp_path / "test.db"
    database = SQLiteDatabase(str(db_path))

    database.initialize()
    assert db_path.exists()

def test_database_table_created(tmp_path):
    db_path = tmp_path / "test.db"
    database = SQLiteDatabase(str(db_path))
    database.initialize()

    with database.connect() as connection:
        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            """).fetchall()
    table_names = {table[0] for table in tables}

    assert "test_reports" in table_names
    assert "validation_results" in table_names