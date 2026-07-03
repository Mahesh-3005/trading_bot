from binance.client import Client

API_KEY = "vfyBrVTuUFIRTvm5ELA0wQxQnpNVlhWTtLf9pMXxRBbBsoKf18s2Jehvqwlz5RkW"
API_SECRET = "DEylGwxANvtqz5BXTHcmpFGUg5JoOPJVuSVDqULnF362L0xKP9ns1kMdSfQn7vbD"

BASE_URL = "https://testnet.binancefuture.com/fapi"

def get_client():
    client = Client(API_KEY, API_SECRET, testnet=True)
    client.FUTURES_URL = BASE_URL
    return client


