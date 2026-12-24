import requests
from client.client_2 import get_user,post_user
from unittest.mock import MagicMock,Mock,patch
import pytest

@pytest.mark.parametrize("user_id,expected_id",[(1,1),(2,2)])
def test_get_user(user_id,expected_id):
    with patch("client.client_2.requests.get")as mock_get:
        mock_response = Mock()
        mock_response.status_code =200
        mock_response.json.return_value = {"id":expected_id,"name":"erdemk"}
        mock_get.return_value=mock_response

        response=get_user(user_id)

        assert response.status_code == 200
        assert response.json()["id"] == expected_id
        assert response.json()["name"] == "erdemk"

def test_post_user():
    with patch ("client.client_2.requests.post") as mock_post:
        mock_response = Mock()
        mock_response.status_code =201
        mock_response.json.return_value = {"id":1,"name":"erdemk"}
        mock_post.return_value=mock_response

        response=post_user()

        assert response.status_code == 201
        assert response.json()["id"] == 1
        assert response.json()["name"] == "erdemk"