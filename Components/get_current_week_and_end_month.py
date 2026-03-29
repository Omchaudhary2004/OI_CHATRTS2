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


def get_expiry_current_and_last_month(underlying_scrip):
    payload_expiry = json.dumps({
      "UnderlyingScrip": underlying_scrip,
      "UnderlyingSeg": "IDX_I"
    })
    conn.request("POST", "/v2/optionchain/expirylist", payload_expiry, headers)
    res = conn.getresponse()
    data = res.read().decode()


    data = json.loads(data)
    data = data["data"]

    cuurent_month_expiry_list = []

    current_month = data[0][5:7]
    # current_month = '04'
    for i in data:
        if i[5:7] == current_month:
            cuurent_month_expiry_list.append(i)

    current_week = cuurent_month_expiry_list[0]

    if len(cuurent_month_expiry_list) == 1:
        current_month = data[1]
    else:
        current_month = cuurent_month_expiry_list[len(cuurent_month_expiry_list) - 1]

    print(cuurent_month_expiry_list)
    print("current week:", current_week)
    print("current month:", current_month)
    data = {"current_week": current_week , "current_month": current_month}
    return data


# -----------------------------------------------------------
# Function: get_expiry_current_and_last_month
#
# Description:
# Fetches list of available expiry dates for given index
# and extracts:
# 1) current week expiry
# 2) current month expiry
#
# Parameters:
# underlying_scrip (int)
#     Security ID of index
#     Example:
#         13 -> NIFTY
#         25 -> BANKNIFTY
#
# headers (dict)
#     Contains authentication details for API request
#
# Returns:
# dict
# {
#   "current_week": "YYYY-MM-DD",
#   "current_month": "YYYY-MM-DD"
# }
#
# Logic:
# 1. Calls expiry list API:
#       /v2/optionchain/expirylist
#
# 2. Filters expiry dates belonging to current month
#
# 3. Selects:
#       first expiry  -> weekly expiry
#       last expiry   -> monthly expiry
#
# Example API response:
# [
#   "2026-04-02",
#   "2026-04-09",
#   "2026-04-16",
#   "2026-04-23",
#   "2026-04-30"
# ]
#
# Example return value:
# {
#   "current_week": "2026-04-02",
#   "current_month": "2026-04-30"
# }
#
# Prints:
# list of current month expiries
# selected weekly expiry
# selected monthly expiry
# -----------------------------------------------------------