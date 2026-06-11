#Trading Bot (Binance Future Testnet)
 A professional, structured Python CLI application to place Narket and Limit orders on the Binance Futures Testnet (USDT-M) with robust input validation, secure API signing, and structured logging.

 trading_bot
 |
 |-bot
 |  |-init.py
    |-client.py  #Binance     Testnet secure

API client
|   |-orders.py #Market & Limit order
 
 placement logic
 |   |-validators.py      #CLIinput validation
    (symbol,side,quantity)
|
|-logging_config.py #structured file and console logging config

|-cli.py #Main Interactive CLI
Application Entry point
|-README.md  #setup and execution guide
|- requirements.txt #project dependencies

#setup instructions
###1. Prerequisites
Make sure you have **Python 3.10+** and **uv** installed on your system.

###2. Virtual Environment Setup & Dependencies
Open your terminal in the project root directory (`trading_bot`) and run:
```bash
#Create and active virtual environment using uv uv venu

#Install required dependencies
uv pip install -r requirements.txt
 #how to run
 uv run cli.py

 ##Assumptions
 * This bot is strictly tested and assumed to run on the **Binance Future Testnet** environment.
 *Users must enter the trading symbols in uppercase format (e/g., `BICUSDT`).

 #Markdown rules
 # = title
 ## = section
 * or - = bullet points
 **text** = bold
 