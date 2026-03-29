import http.client, json
import os
import time
from pathlib import Path
from dotenv import load_dotenv
import config
# Tell it to look one level up (..) from this folder
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

conn = config.conn
headers = config.headers

def get_futures_quote():
    payload_futures = json.dumps({
    "NSE_FNO": [49081, 49082]
    })
    conn.request("POST", "/v2/marketfeed/quote", payload_futures, headers)
    res = conn.getresponse()
    data = res.read().decode()
    return data


# -----------------------------------------------------------
# Function: get_futures_quote
#
# Description:
# Fetches live market quote data for specified futures contracts
# using Dhan API.
#
# Parameters:
# headers (dict)
#     Contains authentication details:
#         access-token
#         client-id
#         Content-Type
#
# Futures Instrument Keys used:
# 49081 -> NIFTY current month FUT
# 49082 -> BANKNIFTY current month FUT
#
# Returns:
# str (JSON string)
#     Raw JSON response containing futures price details.
#
# Response contains:
# - last traded price (LTP)
# - bid price
# - ask price
# - volume
# - open interest
#
# Example return format:
# {
#   "data": {
#       "49081": {
#           "last_price": 22485.5
#       },
#       "49082": {
#           "last_price": 48210.0
#       }
#   }
# }
#
# How data is fetched:
# Sends POST request to:
# /v2/marketfeed/quote
# -----------------------------------------------------------
# def get_futures_quote(headers)