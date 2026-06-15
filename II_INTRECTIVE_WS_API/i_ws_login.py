# Broadcast

"""
The WebSocket API is the most efficient (speed, latency, resource consumption, and bandwidth) way to
receive quotes for instruments across all exchanges during live market hours. A quote consists of fields
such as open, high, low, close, last traded price, 5 levels of bid/offer market depth data etc

Establishing WebSocket connection

To achieve the equivalent WebSocket connection in Python, you can use the websockets library. 
Here's how you can do it:
"""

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
from I_TRADE_API.ii_login import *

async def connect_to_server():

    print("Connecting to WebSocket .... ")

    ssl_context = ssl._create_unverified_context()

    async with websockets.connect(
        "wss://103.226.147.98:14107"
    ) as websocket:

        print("Connected to WebSocket .... ")

        login = {
            "Message": "Login",
            "API_KEY": API_KEY,
            "REQUEST_TOKEN": request_token
        }

        await websocket.send(json.dumps(login))

        print("Login Request Sent to Server .. !")

        while True:

            response = await websocket.recv()
            print(response)

        return

asyncio.run(connect_to_server())

"""
It awaits a message (response) from the server using websocket.recv(). 
If the received message contains the substring "HandShake", it prints "WebSocket connection successful!" indicating that the 
handshake process was successful. 
If the message does not contain "HandShake", it prints "WebSocket connection failed".
"""