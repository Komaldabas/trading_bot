import logging
import os
def setup_logging():
    # Logs folder check/ create
    if not os.path.exists('logs'):
        os.makedirs('logs')

        logger= logging.getLogger("trading_bot")
        logger.setlevel(logging.INFO)
          
          #CLEAR IF HANDLERS ARE ALLREADY THEIR TO AVOID DUPLICATES
        if logger.handlers:
            logger.handlers.clear()

            #FORMATTER:[TIMESTAMP] [LEVEL] Message
            formatter= logging.Formatter('%(asctime)s- %(levelname)s -%(message)s')

            #1.File Handler (to save logs/trading.logs file)
            file_handler =logging.FileHandler('logs/trading.log')
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

            #2. Console Handler (to show on terminal)
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            logger.addHandler(console_handler)

            return logger
        
log = setup_logging()