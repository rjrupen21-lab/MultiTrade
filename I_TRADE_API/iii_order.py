import requests

from I_TRADE_API.i_config import *
from I_TRADE_API.ii_login import *

def place_order(client_id, sec_id, exchange, side, order_type, qty, price, trigger_price):
        
    place_order_url = f"{BASE_URL}/orders/regular"

    place_order_payload = {
        "user_id": client_id,
        "tradingsecurity": str(sec_id),
        "exchange": exchange,
        "transaction_type": side,
        "order_type": order_type,
        "quantity": str(qty),
        "validity": "DAY",
        "price": str(price),
        "trigger_price": str(trigger_price),
        "product": "CNC"
        }

    place_order_headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Api-Version": "3",
        "Authorization": f"{API_KEY}:{request_token}"
        }

    place_order_response = requests.post(
        place_order_url, 
        data=place_order_payload, 
        headers=place_order_headers,
        verify=False
        )

    place_order_data = place_order_response.json()
    
    return place_order_data

""" 
tradingsecurity=string(Unique Security_ID of the script, example "3045")
exchange=string(BSECM, BSECOM, BSEFO,BSEINX, BSEFX, CQG, MCX, NSECD, NSECM, NSEFO, NSEIFSC, NSESLBM, DGCX, IB, MAXXTRADER, NCDEX, NSECOM)
transaction_type=string(BUY/SELL)
order_type=string(MARKET, LIMIT, SL, SL-M)
quantity=string(Example: 10)
validity=string(DAY, IOC, GTT, GTC, OPG, FOK, GTX, GTD, EOS, FAK, ATO, ATC)
price=string(Example: 830.00)
product=string(CNC, NRML)
trigger_price=string(The price at which an order should be triggered (SL, SL-M))
disclosed_quantity=string(Quantity to disclose publicly (for equity trades))
userid =string(
ClientID = The user id of the user, provided by Multitrade Optional.
ManagerID = If manager terminal then ClientID is to be sent in this parameter.)
"""

""" 
Example to place order:-
place_order(client_id="OWN", sec_id=121923, exchange="NSECOM", side="BUY", order_type="SL", qty=1, price=4060, trigger_price=4060 ) 
"""

def orderbook():

    orderbook_url = f"{BASE_URL}/orders"

    orderbook_headers = {
        "Api-Version": "3",
        "Authorization": f"{API_KEY}:{request_token}"
        }

    orderbook_response = requests.get(
        orderbook_url, 
        headers=orderbook_headers,
        verify=False)

    orderbook_data = orderbook_response.json()
    
    return orderbook_data

"""
orderbook_response = orderbook()

for order in orderbook_response["data"]:
    
    # if order["tradingsymbol"] == "CRUDEOIL":
        print(
            f'{order["order_id"]} | '
            f'{order["tradingsymbol"]} | '
            f'{order["exchange"]} | '
            f'{order["transaction_type"]} | '
            f'{order["order_type"]} | '
            f'{order["status"]} | '
            f'{order["price"]} | '
            f'{order["trigger_price"]} | '
            f'{order["average_price"]} | '
            f'{order["pending_quantity"]} | '
            f'{order["order_timestamp"]} | '
            f'{order["exchange_timestamp"]}'       
        )
"""

def modify_order_quantity(client_id, sec_id, order_type, qty, price, trigger_price):

    modify_order_quantity_url = f"{BASE_URL}/orders/regular/{sec_id}"

    modify_order_quantity_payload = {
        "user_id": client_id,
        "order_type": order_type,
        "quantity": str(qty),
        "validity": "DAY",
        "price": str(price),
        "trigger_price": str(trigger_price)
        }

    modify_order_quantity_headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Api-Version": "3",
        "Authorization": f"{API_KEY}:{request_token}"
        }

    modify_order_quantity_response = requests.put(
        modify_order_quantity_url, 
        data=modify_order_quantity_payload, 
        headers=modify_order_quantity_headers,
        verify=False
        )

    modify_order_quantity_data = modify_order_quantity_response.json()
    
    return modify_order_quantity_data

"""
modify_order_quantity(
    client_id="OWN",
    sec_id="",
    order_type="LIMIT",
    qty="",
    price="",
    trigger_price=""
)"""

def cancel_order(sec_id):

    cancel_order_url = f"{BASE_URL}/orders/regular/{sec_id}"

    cancel_order_payload = {}

    cancel_order_headers = {
        "Api-Version": "3",
        'Authorization': f'{API_KEY}:{request_token}'
    }

    cancel_order_response = requests.request(
        "DELETE", 
        cancel_order_url, 
        headers=cancel_order_headers, 
        data=cancel_order_payload,
        verify=False
        )
    
    cancel_order_data = cancel_order_response.json()

    return cancel_order_data

