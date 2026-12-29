import logging

logging.basicConfig(filename = "port_audit.log",level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

scan_result = {
    80:"open",
    443:"open",
    22:"open",
    23:"open",
    3306:"closed"
}

for port,status in scan_result.items():
    if port == 80 and status == "open":
        logging.info(f" Safe {port}")
    elif port == 22 and status == "open":
        logging.warning(f" SSH open on  {port}")
    elif port == 23 and status == "open":
        logging.critical(f"Telnet unencrypted {port}")
    else:
        logging.info(f" safe {port}")
