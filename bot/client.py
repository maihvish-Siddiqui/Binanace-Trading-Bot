from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    # ✅ Use Futures Testnet (BEST for testing)
    client = Client(api_key, api_secret, testnet=True)

    # ✅ IMPORTANT: Set Futures URL manually
    client.FUTURES_URL = "https://testnet.binancefuture.com"

    return client