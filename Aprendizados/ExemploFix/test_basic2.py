import pytest
import requests
from unittest.mock import MagicMock


@pytest.fixture
def mock_response():
    mock = MagicMock(spec= requests.Response)
    mock.status_code = 200
    mock.json_return_value = {"message": "Sucess"}
    mock.return_value = {'message': 'Sucess'}
    return mock
