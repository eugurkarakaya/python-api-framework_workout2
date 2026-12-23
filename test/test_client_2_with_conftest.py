from unittest.mock import patch
import requests
import pytest

from client.client_2 import get_user
from test.conftest import mocking_get_response

@pytest.mark.parametrize("user_id,expected_id",[(1,1),(2,2)])

def test_client_2_get_user(user_id,expected_id,mocking_get_response):
    with patch("client.client_2.requests.get",return_value=mocking_get_response) as mock_get:
        response=get_user(user_id)
        assert response.status_code == 200
        assert response.json()["id"]==expected_id
        assert response.json()["name"] == "Erdem"  #mock'tan gelecek cevap budur

        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/{user_id}")
