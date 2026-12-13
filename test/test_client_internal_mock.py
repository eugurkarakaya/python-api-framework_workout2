from telnetlib import AUTHENTICATION

from client.client import get_user,post_data,get_users_page_limit,get_protected_data
import pytest
from unittest.mock import MagicMock,Mock,patch
import requests

@pytest.mark.parametrize("user_id,expected_id",[(1,1),(2,2),(3,3),(4,4)])
def test_get_user(user_id,expected_id):
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=200
        mock_response.json.return_value={"id":expected_id,"name":"erdemk"}
        mock_get.return_value=mock_response

        response=get_user(user_id)

        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/{user_id}")

        assert response.status_code == 200
        assert response.json().get("id") == expected_id
        assert response.json()["name"]=="erdemk"

def test_post_data():
    with patch("client.client.requests.post")as mock_post:
        mock_response=Mock()
        mock_response.status_code=201
        mock_response.json.return_value={"userid":1,"name":"erdemk"}
        mock_post.return_value=mock_response

        mock_response=post_data()

        assert mock_response.status_code == 201
        assert mock_response.json().get("userid") == 1

        mock_post.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users",json={"userid":1,"name":"Erdem"},headers={"Content-Type": "application/json"})


def test_edge_case_user_id():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=404
        mock_get.return_value=mock_response

        response=get_user(-1)
        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/-1")
        assert response.status_code == 404

def test_negative_test_case_not_found_404():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=404
        mock_get.return_value=mock_response


        response=get_user(9999)

        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/9999")
        assert response.status_code == 404

def test_negative_test_case_internal_Service_Error_505():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=505
        mock_get.return_value=mock_response

        response=get_user(1)
        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users/1")
        assert response.status_code == 505

def test_get_user_timeout():
    with patch("client.client.requests.get")as mock_get:
        mock_get.side_effect=requests.exceptions.Timeout
        with pytest.raises(requests.exceptions.Timeout):
            get_user(1)

def test_get_user_page_limit_wo_parametrize():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=200
        mock_get.return_value=mock_response

        response=get_users_page_limit(2,10)

        assert response.status_code==200

        mock_get.assert_called_once_with("https://jsonplaceholder.typicode.com/users",params={'page':2,'limit':10})


@pytest.mark.parametrize("page,limit",[(1, 5),(2, 10),(3, 20),(5, 100)])
def test_get_users_page_limit(page,limit):
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=200
        mock_get.return_value=mock_response

        response=get_users_page_limit(page,limit)

        assert response.status_code==200
        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/users",params={"page":page,"limit":limit})


def test_get_protected_data():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=200
        mock_get.return_value=mock_response

        response=get_protected_data("abc123")
        assert response.status_code==200

        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/protected",headers={"Authorization":"Bearer abc123"})



def test_invalid_token():
    with patch("client.client.requests.get")as mock_get:
        mock_response=Mock()
        mock_response.status_code=401
        mock_get.return_value=mock_response

        response=get_protected_data("invalid_token")

        assert response.status_code==401
        mock_get.assert_called_once_with(f"https://jsonplaceholder.typicode.com/protected",headers={"Authorization":"Bearer invalid_token"})

def test_get_protected_data_forbidden():
    with patch("client.client.requests.get") as mock_get:
        mock_response = Mock()
        mock_response.status_code = 403
        mock_get.return_value = mock_response

        response = get_protected_data("valid_but_no_permission")

        assert response.status_code == 403

        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/protected",
            headers={
                "Authorization": "Bearer valid_but_no_permission"
            }
        )