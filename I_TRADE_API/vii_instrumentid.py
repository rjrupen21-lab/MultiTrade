import requests

from I_TRADE_API.i_config import *
from I_TRADE_API.ii_login import *

def get_instrumentid(**payload):

    url = f"{BASE_URL}/instrumentid"

    headers = {
        "Api-Version": "3",
        "Authorization": f"{API_KEY}:{request_token}"
    }

    response = requests.get(
        url,
        data=payload,
        headers=headers,
        verify=False
    )

    if response.status_code == 200:
        return response.json()

    print(f"Error: {response.status_code}")
    print(response.text)

    return None

def get_index_instrumentid(symbol, exchange, instrument_type):

    return get_instrumentid(
        symbol=symbol,
        exchange=exchange,
        instrument_type=instrument_type
    )

def get_equity_instrumentid(symbol, exchange, instrument_type):

    return get_instrumentid(
        symbol=symbol,
        exchange=exchange,
        instrument_type=instrument_type,
        expiry_date="EQ"
    )

def get_future_instrumentid(symbol, exchange, instrument_type, expiry_date):

    return get_instrumentid(
        symbol=symbol,
        exchange=exchange,
        instrument_type=instrument_type,
        expiry_date=expiry_date
    )

def get_option_instrumentid(symbol, exchange, instrument_type, expiry_date, strike_price, option_type):

    return get_instrumentid(
        symbol=symbol,
        exchange=exchange,
        instrument_type=instrument_type,
        expiry_date=expiry_date,
        strike_price=strike_price,
        option_type=option_type
    )