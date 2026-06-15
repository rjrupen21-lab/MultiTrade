import requests

from I_TRADE_API.i_config import *
from I_TRADE_API.ii_login import *

def get_expiry(Symbol, Exchange):

    expiry_url = f"{BASE_URL}/expirydate"

    expiry_payload = {
        "symbol":Symbol,
        "exchange":Exchange
    }

    expiry_headers = {
        "Api-Version": "3",
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"{API_KEY}:{request_token}"
    }

    expiry_response = requests.get(
        expiry_url, 
        data=expiry_payload, 
        headers=expiry_headers,
        verify=False
    )

    if expiry_response.status_code == 200:
        return expiry_response.json()

    print(f"Error: {expiry_response.status_code}")
    
    print(expiry_response.text)
    
    return None
