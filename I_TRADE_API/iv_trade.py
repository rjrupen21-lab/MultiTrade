
import requests

from I_TRADE_API.i_config import *
from I_TRADE_API.ii_login import *


def tradebook():

    tradebook_url = f"{BASE_URL}/trades"

    tradebook_payload={}
    
    tradebook_headers = {
        'Api-Version': '3',
        'Authorization': f'{API_KEY}:{request_token}'
        }

    tradebook_response = requests.request(
        "GET", 
        tradebook_url, 
        headers=tradebook_headers, 
        data=tradebook_payload,
        verify=False
        )

    tradebook_data = tradebook_response.json()

    return tradebook_data

tradebook_response = tradebook()


def tradebook_security(order_id):

    tradebook_security_url = f"{BASE_URL}/trades/{order_id}"

    tradebook_security_payload={}
    
    tradebook_security_headers = {
        'Api-Version': '3',
        'Authorization': f'{API_KEY}:{request_token}'
        }

    tradebook_security_response = requests.request(
        "GET", 
        tradebook_security_url, 
        headers=tradebook_security_headers, 
        data=tradebook_security_payload,
        verify=False
        )

    tradebook_security_data = tradebook_security_response.json()

    return tradebook_security_data

tradebook_security_response = tradebook_security()