from bot.client import BinanceTestClient
from bot.logging_config import log 

def place_order(client: BinanceTestClient, symbol: str, side: str, order_type:str,quantity:float,price: float= None):

# Base params for both type of orders
 params ={
    "symbol": symbol,
    "side" : side.upper(),
    "type" : order_type.upper(),
    "quantity" : quantity
}
 
 # for limit orders, special parametres are required
 if params["type"]=="LIMIT":
  if not price:
   raise ValueError("For LIMIT order price should be there")
  params["price"] = price
  params["timeInForce"]="GTC" # Good 'Til Cancelled(Standard type)

  log.info (f"Preparing order execution: {side}{order_type} for {quantity}{symbol}")

  #order execution through client 
  try:
   order_response = client.post_order(params)

   # print success format on Console
   print ("/n" + "="*40)
   print(" ORDER EXECUTION SUCCESSFULLY!")
   print("="*40)
   print(f"Order ID : { order_response.get('orderId')}")
   print (f"Status :{order_response.get('status')}")
   print(f"Executed Qty : {order_response.getc('executedQty')}")
   if order_response.get('price'):
    print(f"Avg Price : {order_response.get('price')}")
    print("="*40 + "\n")

    return order_response

  except Exception as e:
   print(f"\n Order Failed:{str(e)}\n")
   return None

   