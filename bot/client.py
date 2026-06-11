import hmac
import hashlib
import time
import requests
from bot.logging_config import setup_logging
log = setup_logging()

class BinanceTestClient:
    def __init__(self,api_key:str,secret_key:str):
        #Base settings/headers setting
        self.base_url="https://testnet.binance.vision"
        self.api_key = api_key
        self.secret_key = secret_key

        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY":self.api_key})

    def _generate_signature(self,query_string:str)->str:
        #1. This function will make signature from your secret key
        return hmac.new(
            self.secret_key.encode('uft-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
     ).hexdigest()
    
    def post_order(self,params:dict)->dict:
        #2. this main function will send order to Binance
        url = f"{self.base_url}/api/v3/order"
        params['timestamp']= int(time.time()*1000)

        query_string="&".join([f"{k}={v}" for k,v in params.items()])
        signature = self._generate_signature(query_string)

        full_url = f"{url}?{query_string}&signature={signature}"
        log.info(f"Sending API Request to Binance: {params['side']}{params['type']}")

        #try-except to check network error
        try:
            response = self.session.post(full_url,timeout=10)
            response_json = response.json()

            if response.status_code !=200:
                error_msg = response_json.get('msg','Unknown Error')
                log.error(f"Binance API Error:{error_msg}")

                return response_json
            
        except requests.exceptions.RequestException as e:
            log.error(f"Network Failure: {str(e)}")
            raise Exception("Network Error :Binance server didnt get request.")
