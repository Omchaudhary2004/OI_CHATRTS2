import http.client, json
import time
from dotenv import load_dotenv
import os
from Components.get_current_week_and_end_month import get_expiry_current_and_last_month
from Components.get_futures import get_futures_quote
from Components.get_options import get_options_quote
from Components.get_expiry_lists import get_expiry_list
from Components.fetch_everythings import fetch_all
from Components.save_to_db import save_to_db
load_dotenv()
conn = http.client.HTTPSConnection("api.dhan.co")
banknifty = 25
nifty = 13

headers = {
    "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0ODU4MTc4LCJpYXQiOjE3NzQ3NzE3NzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.gT90DNdwcQ8H5OC39ixqtm1JSZUcVCC5HlSolIFQnEvsOeV89Ef22GvwhLEYw_ZuwlcOusVV2GxKpNK9-MEAtw",
    "client-id": "1110899963",
    "Content-Type": "application/json"
}



nifty_expiry_dates = get_expiry_current_and_last_month(nifty)
banknifty_expiry_dates = get_expiry_list(banknifty)
banknifty_expiry_dates = json.loads(banknifty_expiry_dates)


data = fetch_all(nifty , banknifty , nifty_expiry_dates,banknifty_expiry_dates["data"][0])
print(data)
save_to_db(data)

