from test_basic2 import *

def test_api_call_whith_mock1(mock_response):
    response = mock_response
    assert response.status_code == 200
    assert response.json() == {'message': 'Sucess'}

def test_api_call_whith_mock2(mock_response):
    response = mock_response
    assert response.status_code == 200
    assert response.json() == {'message': 'Sucess'}