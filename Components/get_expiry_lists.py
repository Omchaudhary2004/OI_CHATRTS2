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

def get_expiry_list(underlying_scrip):
    payload_expiry = json.dumps({
    "UnderlyingScrip": underlying_scrip,
    "UnderlyingSeg": "IDX_I"
    })
    conn.request("POST", "/v2/optionchain/expirylist", payload_expiry, headers)
    res = conn.getresponse()
    data = res.read().decode()
    return data

# returns all the expieres of that particular underlaying script eg(nifty = 13 , bannifty = 25)
#{"data":["2026-03-30","2026-04-07","2026-04-13","2026-04-21","2026-04-28","2026-05-05","2026-05-26","2026-06-30","2026-09-29","2026-12-29","2027-06-29","2027-12-28","2028-06-27","2028-12-26","2029-06-26","2029-12-24","2030-06-25","2030-12-31"],"status":"success"}

# print(get_expiry_list(25))