import os

import requests

NETHERMIND_RPC_URL = os.environ.get("NETHERMIND_RPC_URL", "http://localhost:8545")


def get_contract_execution(contract_address):
    payload = {
        "jsonrpc": "2.0",
        "method": "eth_getCode",
        "params": [contract_address, "latest"],
        "id": 1,
    }
    response = requests.post(NETHERMIND_RPC_URL, json=payload, timeout=10)
    return response.json()


if __name__ == "__main__":
    print(get_contract_execution(os.environ.get("CONTRACT_ADDRESS", "0xYourSmartContractAddress")))
