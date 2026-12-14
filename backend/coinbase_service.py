import os

import requests

COINBASE_API_KEY = os.environ.get("COINBASE_API_KEY", "")


def get_user_wallet_balance():
    if not COINBASE_API_KEY:
        raise RuntimeError("COINBASE_API_KEY environment variable is not set")
    url = "https://api.coinbase.com/v2/accounts"
    headers = {"Authorization": f"Bearer {COINBASE_API_KEY}"}
    response = requests.get(url, headers=headers, timeout=10)
    return response.json()


if __name__ == "__main__":
    print(get_user_wallet_balance())
