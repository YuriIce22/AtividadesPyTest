import pytest
import sqlalchemy
from sqlalchemy import *

@pytest.fixture
def database_connection():
    engine = sqlalchemy.create_engine('sqlite:///:memory:')
    connection = engine.connect()
    yield connection
    connection.close()