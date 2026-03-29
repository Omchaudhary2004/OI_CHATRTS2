# import http.client, json
#
# conn = http.client.HTTPSConnection("api.dhan.co")
#
# payload = json.dumps({
#   "securityId": "13",
#   "exchangeSegment": "IDX_I",
#   "instrument": "INDEX",
#   "interval": "1",
#   "fromDate": "2026-03-27",
#   "toDate": "2026-03-27"
# })
#
# headers = {
#   "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0Nzc0NTM4LCJpYXQiOjE3NzQ2ODgxMzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.UHXHn9X3w8qyX6V5JHx1fMOZaqvM5Vrx99DqIxlSc_tPQ8ThALnu7YW0gZ11CE-j9yUBNkTZY0CSbfnDEpnP8w",
#   "Content-Type": "application/json"
# }
#
# conn.request("POST", "/v2/charts/intraday", payload, headers)
#
# res = conn.getresponse()
# print(res.read().decode())
#

# import http.client, json

# conn = http.client.HTTPSConnection("api.dhan.co")

# # payload = json.dumps({
# #     "UnderlyingScrip": 13,
# #     "UnderlyingSeg": "IDX_I"
# # })
# payload = json.dumps({
#     "UnderlyingScrip":13,
#     "UnderlyingSeg":"IDX_I",
#     "Expiry":"2026-03-30"
# })
# headers = {
#     "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0Nzc0NTM4LCJpYXQiOjE3NzQ2ODgxMzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.UHXHn9X3w8qyX6V5JHx1fMOZaqvM5Vrx99DqIxlSc_tPQ8ThALnu7YW0gZ11CE-j9yUBNkTZY0CSbfnDEpnP8w",
#     "client-id": "1110899963",
#     "Content-Type": "application/json"
# }

# conn.request("POST", "/v2/optionchain", payload, headers)

# res = conn.getresponse()
# print(res.read().decode())

# file_content = res.read().decode()

# with open("example.txt", "w") as file:
#     file.write(file_content)
# nifty current month futures
# nifty current week options 
# nifty monthly options 
# banknifty current month furtes
# banknifty monthly options
# import http.client, json

# conn = http.client.HTTPSConnection("api.dhan.co")

# # get expiry list
# payload = json.dumps({
#  "UnderlyingScrip": 13,
#  "UnderlyingSeg": "IDX_I"
# })

# headers = {
#  "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0Nzc0NTM4LCJpYXQiOjE3NzQ2ODgxMzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.UHXHn9X3w8qyX6V5JHx1fMOZaqvM5Vrx99DqIxlSc_tPQ8ThALnu7YW0gZ11CE-j9yUBNkTZY0CSbfnDEpnP8w",
#  "client-id": "1110899963",
#  "Content-Type": "application/json"
# }

# conn.request("POST", "/v2/optionchain/expirylist", payload, headers)

# res = conn.getresponse()
# expiry_data = json.loads(res.read().decode())

# expiry = expiry_data["data"][0]   # nearest expiry
# print("Nearest Expiry:", expiry)
# # fetch option chain
# payload = json.dumps({
#  "UnderlyingScrip": 13,
#  "UnderlyingSeg": "IDX_I",
#  "Expiry": expiry
# })

# conn.request("POST", "/v2/optionchain", payload, headers)

# res = conn.getresponse()
# data = res.read().decode()


# print(data)

# with open("nifty_option_chain.json","w") as f:
#  f.write(data)


# def fetch_option_chain(security_id, exchange_segment, expiry):
#     payload = json.dumps({
#         "UnderlyingScrip": security_id,
#         "UnderlyingSeg": exchange_segment,
#         "Expiry": expiry
#     })
#     conn.request("POST", "/v2/optionchain", payload, headers)
#     res = conn.getresponse()
#     return res.read().decode()



# import http.client
# import json
# from datetime import datetime

# ACCESS_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0Nzc0NTM4LCJpYXQiOjE3NzQ2ODgxMzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.UHXHn9X3w8qyX6V5JHx1fMOZaqvM5Vrx99DqIxlSc_tPQ8ThALnu7YW0gZ11CE-j9yUBNkTZY0CSbfnDEpnP8w"
# CLIENT_ID = "1110899963"

# HEADERS = {
#     "access-token": ACCESS_TOKEN,
#     "client-id": CLIENT_ID,
#     "Content-Type": "application/json"
# }

# INSTRUMENTS = {
#     "NIFTY":     {"UnderlyingScrip": 13,  "UnderlyingSeg": "IDX_I"},
#     "BANKNIFTY": {"UnderlyingScrip": 25,  "UnderlyingSeg": "IDX_I"},
# }


# def get_connection():
#     return http.client.HTTPSConnection("api.dhan.co")


# def fetch_expiry_list(conn, scrip: int, seg: str) -> list[str]:
#     """Returns sorted list of expiry dates (YYYY-MM-DD) for the given underlying."""
#     payload = json.dumps({"UnderlyingScrip": scrip, "UnderlyingSeg": seg})
#     conn.request("POST", "/v2/optionchain/expirylist", payload, HEADERS)
#     res = conn.getresponse()
#     data = json.loads(res.read().decode())
#     return data["data"]  # already sorted nearest → farthest


# def classify_expiries(expiry_list: list[str]):
#     """
#     Splits expiry list into:
#       - weekly  : nearest expiry (current week)
#       - monthlies: expiries that are end-of-month (last Thursday of month)
#                    → [0] = current month, [1] = next month, ...
    
#     Dhan returns expiries as 'YYYY-MM-DD'. Monthly expiries fall on the
#     last Thursday of each month; we detect them by checking whether any
#     later expiry in the SAME calendar month exists — if not, it's monthly.
#     """
#     dates = [datetime.strptime(e, "%Y-%m-%d") for e in expiry_list]

#     weekly = expiry_list[0]  # always the nearest expiry

#     # A monthly expiry = the LAST expiry within its (year, month)
#     seen_month = {}
#     for d, raw in zip(dates, expiry_list):
#         key = (d.year, d.month)
#         seen_month[key] = raw          # overwrite → last one per month wins

#     monthlies = list(seen_month.values())  # ordered because dict preserves insertion order

#     return weekly, monthlies


# def fetch_option_chain(conn, scrip: int, seg: str, expiry: str) -> dict:
#     """Fetches option chain for a given underlying + expiry."""
#     payload = json.dumps({
#         "UnderlyingScrip": scrip,
#         "UnderlyingSeg": seg,
#         "Expiry": expiry
#     })
#     conn.request("POST", "/v2/optionchain", payload, HEADERS)
#     res = conn.getresponse()
#     return json.loads(res.read().decode())


# def fetch_futures_chain(conn, scrip: int, seg: str, expiry: str) -> dict:
#     """
#     Dhan doesn't have a separate futures endpoint in optionchain —
#     futures data (LTP, OI, volume) is embedded inside the option chain
#     response under the 'futureData' / top-level fields.
#     We reuse fetch_option_chain and extract futures info.
#     """
#     return fetch_option_chain(conn, scrip, seg, expiry)


# def fetch_all_instruments() -> dict:
#     """
#     Master function — fetches:
#       1. NIFTY    current month futures
#       2. NIFTY    current week options
#       3. NIFTY    monthly options  (current + next months)
#       4. BANKNIFTY current month futures
#       5. BANKNIFTY monthly options (current + next months)

#     Returns a nested dict keyed by instrument → data type → payload.
#     """
#     results = {}

#     for name, cfg in INSTRUMENTS.items():
#         conn = get_connection()          # fresh connection per instrument
#         scrip = cfg["UnderlyingScrip"]
#         seg   = cfg["UnderlyingSeg"]

#         print(f"\n{'='*50}")
#         print(f"Fetching expiry list for {name} ...")
#         expiry_list = fetch_expiry_list(conn, scrip, seg)
#         print(f"  All expiries: {expiry_list[:6]} ...")  # show first 6

#         weekly, monthlies = classify_expiries(expiry_list)
#         current_month_expiry = monthlies[0]

#         print(f"  Current week expiry : {weekly}")
#         print(f"  Current month expiry: {current_month_expiry}")
#         print(f"  Monthly expiries    : {monthlies[:3]}")

#         results[name] = {}

#         # ── 1 & 4 : Current month FUTURES ────────────────────────────────
#         print(f"\n  [{name}] Fetching current month futures ({current_month_expiry}) ...")
#         conn = get_connection()
#         results[name]["current_month_futures"] = {
#             "expiry": current_month_expiry,
#             "data":   fetch_futures_chain(conn, scrip, seg, current_month_expiry)
#         }

#         # ── 2 : Current week OPTIONS (NIFTY only) ────────────────────────
#         if name == "NIFTY":
#             print(f"\n  [{name}] Fetching current week options ({weekly}) ...")
#             conn = get_connection()
#             results[name]["current_week_options"] = {
#                 "expiry": weekly,
#                 "data":   fetch_option_chain(conn, scrip, seg, weekly)
#             }

#         # ── 3 & 5 : Monthly OPTIONS ───────────────────────────────────────
#         results[name]["monthly_options"] = {}
#         for expiry in monthlies[:2]:   # current + next month
#             print(f"\n  [{name}] Fetching monthly options ({expiry}) ...")
#             conn = get_connection()
#             results[name]["monthly_options"][expiry] = fetch_option_chain(
#                 conn, scrip, seg, expiry
#             )

#     return results


# # ── Entry point ───────────────────────────────────────────────────────────────
# if __name__ == "__main__":
#     all_data = fetch_all_instruments()

#     # Save everything to a single JSON file
#     with open("market_data.json", "w") as f:
#         json.dump(all_data, f, indent=2)

#     print("\n\nDone! Data saved to market_data.json")

#     # Quick summary
#     for instrument, categories in all_data.items():
#         print(f"\n{instrument}:")
#         for cat, val in categories.items():
#             if cat == "monthly_options":
#                 for exp in val:
#                     print(f"  monthly_options [{exp}] → fetched")
#             else:
#                 print(f"  {cat} [{val['expiry']}] → fetched")


import http.client, json
import time
from datetime import datetime

conn = http.client.HTTPSConnection("api.dhan.co")
banknifty = 25
nifty = 13

headers = {
    "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0ODU4MTc4LCJpYXQiOjE3NzQ3NzE3NzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.gT90DNdwcQ8H5OC39ixqtm1JSZUcVCC5HlSolIFQnEvsOeV89Ef22GvwhLEYw_ZuwlcOusVV2GxKpNK9-MEAtw",
    "client-id": "1110899963",
    "Content-Type": "application/json"
}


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

# print(get_expiry_list(nifty))
print(datetime.now())
# print(get_expiry_list(banknifty))
# data = ["2026-03-30","2026-04-07","2026-04-13","2026-04-21","2026-04-28","2026-05-05","2026-05-26","2026-06-30","2026-09-29","2026-12-29","2027-06-29","2027-12-28","2028-06-27","2028-12-26","2029-06-26","2029-12-24","2030-06-25","2030-12-31"]
# print(data[0][5:7])

print(get_expiry_list_(13))
