import http.client, json
import os
import time
from pathlib import Path
from dotenv import load_dotenv
import config
from Components.get_current_week_and_end_month import get_expiry_current_and_last_month
from Components.get_futures import get_futures_quote
from Components.get_options import get_options_quote
from Components.get_expiry_lists import get_expiry_list

# Tell it to look one level up (..) from this folder
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

conn = config.conn
headers = config.headers


def fetch_all(nifty , banknifty ,  nifty_expiry_dates,banknifty_expiry_dates ):
    futures = get_futures_quote()
    time.sleep(1)
    nifty_currrent = get_options_quote(nifty, nifty_expiry_dates["current_week"])
    time.sleep(4)
    nifty_monthly = get_options_quote(nifty, nifty_expiry_dates["current_month"])
    time.sleep(4)
    banknifty_data = get_options_quote(banknifty, banknifty_expiry_dates)
    all_data = {"futures":futures,"nifty_currrent":nifty_currrent , "nifty_monthly":nifty_monthly, "banknifty":banknifty_data}
    return all_data



"""
Fetches combined market data for NIFTY and BANKNIFTY including
futures prices and options chain for current week and monthly expiry.

Parameters
----------
nifty : int
    Security ID of NIFTY index.
    Example:
        13 -> NIFTY

banknifty : int
    Security ID of BANKNIFTY index.
    Example:
        25 -> BANKNIFTY

nifty_expiry_dates : dict
    Dictionary containing expiry dates for NIFTY options.
    Expected format:
    {
        "current_week": "YYYY-MM-DD",
        "current_month": "YYYY-MM-DD"
    }

banknifty_expiry_dates : str or dict
    Expiry date for BANKNIFTY options.
    Expected:
        "YYYY-MM-DD"
    OR
    {
        "current_month": "YYYY-MM-DD"
    }

Returns
-------
dict
    Dictionary containing futures and options data:

    {
        "futures": str (JSON),
        "nifty_currrent": str (JSON),
        "nifty_monthly": str (JSON),
        "banknifty": str (JSON)
    }

    futures:
        Live quote data for NIFTY FUT and BANKNIFTY FUT.

    nifty_currrent:
        Option chain data for NIFTY current weekly expiry.

    nifty_monthly:
        Option chain data for NIFTY monthly expiry.

    banknifty:
        Option chain data for BANKNIFTY monthly expiry.

Data Source
-----------
Uses Dhan API endpoints:

    /v2/marketfeed/quote      -> Futures prices
    /v2/optionchain           -> Options chain data

Notes
-----
time.sleep() is used between API calls to avoid hitting rate limits.
Returned values are raw JSON strings which can be parsed using json.loads().
"""