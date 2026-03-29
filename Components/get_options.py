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

def get_options_quote(underlying_scrip, expiry):
    payload_options = json.dumps({
    "UnderlyingScrip":underlying_scrip,
    "UnderlyingSeg":"IDX_I",
    "Expiry":expiry
    })
    conn.request("POST", "/v2/optionchain", payload_options, headers)
    res = conn.getresponse()
    data = res.read().decode()
    return data


# -----------------------------------------------------------
# Function: get_options_quote
#
# Description:
# Fetches option chain data for a given underlying index
# (e.g., NIFTY = 13, BANKNIFTY = 25) for a specific expiry date
# using Dhan API.
#
# Parameters:
# underlying_scrip (int)
#     Security ID of underlying index
#     Example:
#         13 -> NIFTY
#         25 -> BANKNIFTY
#
# expiry (str)
#     Expiry date in YYYY-MM-DD format
#     Example:
#         "2026-04-02" -> weekly expiry
#         "2026-04-30" -> monthly expiry
#
# Returns:
# str (JSON string)
#     Raw JSON response containing option chain data.
#
# Response contains:
# - strike prices
# - CE (Call option) data
# - PE (Put option) data
# - LTP (last traded price)
# - volume
# - open interest
#
# Example return format:
# {
#   "data": {
#       "22400": {
#           "CE": {...},
#           "PE": {...}
#       },
#       "22500": {
#           "CE": {...},
#           "PE": {...}
#       }
#   }
# }
#
# How data is fetched:
# Sends POST request to:
# /v2/optionchain
# -----------------------------------------------------------
# def get_options_quote(underlying_scrip, expiry)