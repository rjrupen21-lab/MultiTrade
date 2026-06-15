#--------------------------
""" Credential """
Symbol = "CRUDEOIL"
Exchange = "MCX"
fut_instrument = "FUTCOM"
opt_instrument = "OPTFUT"
STRIKE_STEP = 50
#--------------------------


import sys
import os
import json
import asyncio
import websockets
import ssl

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from I_TRADE_API.i_config import *
from I_TRADE_API.vi_expiry import get_expiry
from I_TRADE_API.vii_instrumentid import get_future_instrumentid

# ----------------------------
# Get nearest expiry
# ----------------------------

expiry_data = get_expiry(
    Symbol=Symbol,
    Exchange=Exchange
)

print(f"\nExpiry Response for {Symbol}:", expiry_data)
# print(json.dumps(expiry_data, indent=4))

# nearest_expiry = expiry_data["data"][0]
# print(f"\nNearest Expiry: {nearest_expiry}")

# ----------------------------
# Get Future Security ID
# ----------------------------
"""
future_data = get_future_instrumentid(
    symbol=Symbol,
    exchange=Exchange,
    instrument_type=fut_instrument,
    expiry_date=nearest_expiry
)

print(f"\nFuture Instrument Response:")
print(json.dumps(future_data, indent=4))

# Adjust this according to actual API response
try:
    sec_id = future_data["data"]["sec_id"]
except:
    sec_id = future_data["data"][0]["sec_id"]

print(f"\nFuture Security ID of {Symbol}: {sec_id}")
"""

# ----------------------------
# ATM CALCULATE
# ----------------------------
"""
def get_atm_strike(ltp):
    
    return int(
        round(float(ltp) / STRIKE_STEP) * STRIKE_STEP
    )
"""
# ----------------------------
# WebSocket Connection
# ----------------------------
""""
async def connect_to_market():

    print("\nConnecting to WebSocket...")

    ssl_context = ssl._create_unverified_context()

    try:

        async with websockets.connect(
            "wss://103.226.147.98:14107",
            ssl=ssl_context
        ) as websocket:

            print("Connected to WebSocket")

            # Handshake
            handshake = await websocket.recv()

            print("\nHandshake Response:")
            print(handshake)

            # Subscribe
            subscribe_message = {
                "Message": "Broadcast",
                "EXC": Exchange,
                "SECID": str(sec_id)
            }

            print("\nSending Subscription:")
            print(json.dumps(subscribe_message, indent=4))

            await websocket.send(
                json.dumps(subscribe_message)
            )

            print(f"Subscribed to {Symbol}")
            print(f"\nWaiting for Live Data of {Symbol}...\n")

            while True:

                response = await websocket.recv()

                try:
                    data = json.loads(response)
                    print(json.dumps(data, indent=4))

                    # -------------------
                    # Extract LTP
                    # -------------------

                    ltp = float(data["LTP"])

                    atm = get_atm_strike(ltp)

                    print(
                        f"LTP = {ltp} | ATM = {atm}"
                    )

                    # New ATM Found

                    if atm != current_atm:

                        current_atm = atm

                        ce_data = get_option_instrumentid(
                            symbol=Symbol,
                            exchange=Exchange,
                            instrument_type=option_instrument,
                            expiry_date=nearest_expiry,
                            strike_price=atm,
                            option_type="CE"
                        )

                        pe_data = get_option_instrumentid(
                            symbol=Symbol,
                            exchange=Exchange,
                            instrument_type=option_instrument,
                            expiry_date=nearest_expiry,
                            strike_price=atm,
                            option_type="PE"
                        )

                        try:

                            ce_sec_id = ce_data["data"]["sec_id"]
                            pe_sec_id = pe_data["data"]["sec_id"]

                        except:

                            ce_sec_id = ce_data["data"][0]["sec_id"]
                            pe_sec_id = pe_data["data"][0]["sec_id"]

                        print("\n===================")
                        print(f"{Symbol} : {ltp}")
                        print(f"ATM Strike : {atm}")
                        print("===================\n")

                except Exception as e:

                    print("Raw Response:")
                    print(response)
                    print("Error:", e)

    except websockets.exceptions.ConnectionClosed as e:

        print(f"\nConnection Closed: {e}")

    except Exception as e:

        print(f"\nWebSocket Error: {e}")


if __name__ == "__main__":

    asyncio.run(connect_to_market())"""