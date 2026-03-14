import os
from binance.client import Client  # type: ignore
from dotenv import load_dotenv # type: ignore
from bot.logging_config import setup_logger

logger = setup_logger()

class BinanceClient:
    def __init__(self):
        load_dotenv() # type: ignore
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("Binance Futures Testnet client initialzed ")

    def get_client(self):
        return self.client
    
    def test_connection(self):
        try:
            account_info = self.client.futures_account()
            logger.info("Successfully connected to Binance Futures Testnet")
            return account_info
        except Exception as e:
            logger.error(f"Connection test Failed : {e}")
            raise