from build_sql import *

def test_database_connection(database_connection):
    result = database_connection.execute(text("SELECT 1"))
    assert result.fetchone()[0] == 1