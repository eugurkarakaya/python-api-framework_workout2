import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_user(user_id):
    response=requests.get(f"{BASE_URL}/users/{user_id}")
    return response

def post_user():
    payload = {
        "userid":1,
        "name":"Erdemk"
    }

    headers = {"Content-Type":"application/json"}

    response=requests.post(f"{BASE_URL}/users",json=payload,headers=headers)
    return response