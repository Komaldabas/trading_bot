import sys
from colorama import init, Fore, Style
from bot.client import BinanceTestClient
from bot.orders import place_order
from bot.validators import validate_symbol, validate_quantity,validate_price
from bot.logging_config import setup_logging
log = setup_logging() 

#initalize colorama for terminal color
init (autoreset=True)
# put Binance testnet keys here
API_KEY = "1ZFMIMhAQkpqQT3jX9chYNUEYKhNKH8zypC3q9Vvpx4VgkPufSbsD84dEAawvP1Y"
SECRET_KEY ="qevjJcVDHW1Cuk1n8Ij37yEC4SWUy6HRODSvUO7wMp7EVLZncoGQoNjzMvEBiZD8"

def show_menu():
    print(Fore.CYAN + "\n" + "="*45)
    print (Fore.YELLOW + "  PRIMETRADE.AI TRADING BOT (TESTNET)   ")
    print( Fore.CYAN + "="*45)
    print( Fore.YELLOW + "1." + Fore.WHITE +"Place MARKET Order")
    print( Fore.YELLOW + "2." + Fore.WHITE +"Place LIMIT Order")
    print( Fore.YELLOW + "3." + Fore.RED +"Exit")
    print(Fore.CYAN + "="*45)

def main():
    # whether user has entered the keys
    if API_KEY =="1ZFMIMhAQkpqQT3jX9chYNUEYKhNKH8zypC3q9Vvpx4VgkPufS…" or SECRET_KEY=="qevjJcVDHW1Cuk1n8Ij37yEC4SWUy6HRODSvUO7wMp7EVLZnco…":
        print (Fore.RED +"Error: pls insert your API_KEY and SECRET_KEY!")
        sys.exit(1)

        #Binance initialise clients
        try:
            client = BinanceTestClient(API_KEY,SECRET_KEY)
            log.info("Trading Bot CLI started successfully.")
        except Execution as e:
            print(Fore.RED + f"Client init fail:{e}")
            sys.exit(1)

            while True:
                show_menu()
                choice = input (Fore.GREEN + "choose your option (1-3):").strip()

                if choice =='3':
                    print(Fore.MAGENTA + "\nBot is closing.Bye!")
                    break

                if choice not in ['1','2']:
                    print(Fore.RED + "wrong option! please choose 1,2 or 3")
                    continue
                order_type = "MARKET" if choice =='1' else "LIMIT"
                print(Fore.CYAN +f"\n---[{order_type} ORDER DETAILS]---")

                #1. Symbol Input & Validation
                try:
                    raw_symbol = input("insert Trading pair(e.g.,BTCUSDT):")
                    symbol =validate_symbol(raw_symbol)
                except ValueError as e:
                    print(Fore.RED +f" Input Error:{str(e)}")
                    continue

                #2. Side Input (BUY/SELL)
                side = input("Choose Side (BUY or SELL):").strip().upper()
                if side not in ['BUY','SELL']:
                    print(Fore.RED+ "Input Error: Side can only SELL OR BUY.")
                    continue

                #3. Quantity Input & Validation
                try:
                    raw_qty =input("Insert Quantity (e.g.,0.01):")
                    quantity = validate_quantity(raw_qty)
                except ValueError as e:
                    print(Fore.RED +F"Input Error:{str(e)}")
                    continue

                #4. Price Input & Validation(only for LIMIT order)
                price = None
                if order_type=="LIMIT":
                   try:
                       raw_price= input("Insert Price (e.g., 65000):")
                       price = validate_price(raw_price, order_type)
                   except ValueError as e:
                       print(Fore.RED+ f"Input Error:{str(e)}")
                       continue
                   #order execution 
                   print (Fore.YELLOW+ "\n Order is in processing, please wait...")
                   place_order(client,symbol,side,order_type,quantity,price)

if __name__ =="__main__":
    while True:
      show_menu()
      choice = input ("Enter option (1-3):")

      if choice == "1":
          print("\nExecuting Market Order...\n")
          symbol= input("Enter Symbol (e.g.,BTCUSDT):")
          side = input ("Enter Side (BUY/SELL):")
          quantity = input ("Enter Quantity:")

          print (f"\nPlacing Market order for {quantity} {symbol}({side})...\n")
          input ("Press Enter to go back to menu...")
          
      elif choice =="2":
          print ("\nExecuting Limit Order...\n")
          symbol= input("Enter Symbol (e.g.,BTCUSDT):")
          side = input ("Enter Side (BUY/SELL):")
          quantity = input ("Enter Quantity:")
          price = input("Enter Price:")
          print (f"\nPlacing Limit order for {quantity} {symbol}({side})...\n")
          input ("Press Enter to go back to menu...")
      elif choice =="3":
          print("\nExecuting bot...Goodbye!")
          break
      else:
          print("\nInvalid choice! Please try again.\n")
