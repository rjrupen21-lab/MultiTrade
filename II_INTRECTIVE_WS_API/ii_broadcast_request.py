# Broadcast Request

"""
The script establishes a WebSocket connection to a server, sends a "Broadcast" message upon receiving a handshake, 
and processes and prints the received broadcast messages containing market data.
"""

"""
Request Structure -

{"Message": "Broadcast",
"EXC": "NSECM",
"SECID": "3045"}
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

async def connect_to_server():

    print("Connecting to WebSocket .... ")

    ssl_context = ssl._create_unverified_context()

    try:
        async with websockets.connect(
            "wss://103.226.147.98:14107",
            ssl=ssl_context
        ) as websocket:

            response = await websocket.recv()

            print("Handshake Response: ", response)

            # Subscribe request
            security = {
                "Message": "Broadcast",
                "EXC": Exchange,
                "SECID": sec_id,
            }

            print("Sending Subscription: ",security)

            await websocket.send(
                json.dumps(security)
            )

            print("Waiting for Market Data...")

            while True:

                response = await websocket.recv()

                print(response)

    except websockets.exceptions.ConnectionClosed as e:

        print(f"Connection Closed: {e}")

    except Exception as e:

        print(f"WebSocket Error: {e}")
    
    return

asyncio.run(connect_to_server())
