import requests
import  csv
from datetime import datetime

from I_TRADE_API.i_config import *
from I_TRADE_API.ii_login import *

def instruments():

    instruments_url = f"{BASE_URL}/instruments"

    instruments_headers = {
        'Api-Version': '3',
        'Authorization': f'{API_KEY}:{request_token}',   
        'Content-Type':'application/x-www-form-urlencoded'
        }

    instruments_response = requests.get(
        instruments_url, 
        headers=instruments_headers,
        verify=False)

    if instruments_response.status_code == 200:

        current_date = datetime.now().strftime("%d%m%Y")
        file_name = f"instrument_commodity_{current_date}.csv"

        with open(file_name, "wb") as file:            
            file.write(instruments_response.content)

        print(f"Data has been written to {file_name} successfully.")

    else:
        print(f"Error: {instruments_response.status_code}")

file_name = instruments()

print(file_name)