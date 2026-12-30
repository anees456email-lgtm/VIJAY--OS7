import logging

logging.basicConfig(filename="error_demo.log",level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")
try:
    user = int(input("Enter port: "))
    logging.info(" Accepted ")
except ValueError as error:
    logging.exception(" Port conversion failed")
