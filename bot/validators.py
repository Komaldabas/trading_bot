def validate_symbol(symbol: str) ->str:
    if not symbol or not isinstance(symbol,str):
        raise ValueError("symbol should not be empty")
    #Binance testnet usually takes uppercase
    return symbol.strip().upper()

def validate_quantity(quantity:float)-> float:
    try:
       qty = float(quantity)
       if qty<=0:
           raise ValueError("if Quantity is greater than 0!")
       return qty   
    except ValueError:
     raise ValueError("Quantity should be a valid number!")
def validate_price(price: float, order_type:str)-> float:
   if order_type.upper()=="LIMIT":
       try:
           prc = float(price)
           if prc <=0:
                 raise ValueError (" For LIMIT order Price should be greater than 0!")
           return prc
       except ValueError:
        raise ValueError("Price should be of valid number!")
   return 0.0
