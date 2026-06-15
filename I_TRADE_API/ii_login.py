import urllib3
urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
    )

import requests

from I_TRADE_API.i_config import *

#======
# LOGIN
#======

def login():

    login_url = f"{BASE_URL}/connect/login"

    login_payload = {
        "api_key": API_KEY,
        "api_secrets": API_SECRET
        }

    login_headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Api-Version": "3"
        }

    login_response = requests.post(
        login_url, 
        data=login_payload, 
        headers=login_headers,
        verify=False
        )

    login_data = login_response.json()

    return login_data

login_response = login()
"""
print(login_response)
{'status': 'successful', 'data': {'request_token': 'g#U*K1RWCG3Vvcc#nx&Z'}}
"""
request_token = login_response["data"]["request_token"]
print("Token :",request_token)

def get_token():

    token_url = f"{BASE_URL}/session/token"

    token_headers = {
        "Api-Version": "3",
        "Authorization": f"{API_KEY}:{request_token}"
        }

    token_response = requests.get(
        token_url, 
        headers=token_headers,
        verify=False
        )

    token_data = token_response.json()
    
    return token_data

token_response = get_token()
"""
print(token_response)
{'status': 'successful', 'data': {'user_type': '2', 'email': 'abc@gmail.com', 'user_name': 'NileshkumarBrahmbhatt', 
'user_shortname': 'NileshkumarBrahmbhatt', 'broker': '', 'exchanges': '', 'products': ['CNC', 'NRML', 'MIS'], 'avatar_url': '', 
'user_id': 'RUP501', 'api_key': '', 'acess_token': 'g#U*K1RWCG3Vvcc#nx&Z', 'order-types': ['MARKET', 'LIMIT', 'SL', 'SL-M'], 
'login_time': '2026-06-1320:22:11'}}
 """
access_token = token_response["data"]["acess_token"]
print("Access Token :",access_token)
