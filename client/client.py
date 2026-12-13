import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_user(user_id):
    response=requests.get(f"{BASE_URL}/users/{user_id}")
    return response

def post_data():
    payload={
        "userid":1,
        "name":"Erdem" #comment line fro github
    }

    headers={
        "Content-Type":"application/json"
    }

    response=requests.post(f"{BASE_URL}/users",json=payload,headers=headers)
    return response


def get_users_page_limit(page,limit):
    response=requests.get(f"{BASE_URL}/users",params={"page":page,"limit":limit})
    return response

def get_protected_data(token):
    headers={"Authorization":f"Bearer {token}"}

    response=requests.get(f"{BASE_URL}/protected",headers=headers)
    return response
