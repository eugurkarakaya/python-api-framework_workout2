import unittest.mock as patch
import pytest
import requests
from client.client_2 import get_user,post_user
from test.conftest import mocking_get_response,mocking_post_response

@pytest.mark.parametrize("user_id,expected_id",[(1,1),(2,2)])
def test_get_user(user_id,expected_id,mocking_get_response):
    with patch("client.client2.requests.get",return_value=mocking_get_response) as mock_get:
        response=get_user(user_id)
        assert response.status_code == 200
        assert response.json()["id"] == expected_id
        assert response.json()["name"] == "Erdemk"

        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/{user_id}")
