# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print()
print("\033[1;3;36m          ===== ​​​Recursive_Audit.py  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[0m")
print()
security = {"firewall":{"SSH":"Allow","https":"Allow","internal network":{"Dns":"Allow","Dhcp":"Review","private network":{"Vpn":"Allow","web security":
{"tls":"Allow","Ftp":"Block"}}}}}
def audit(data):
    for key,value in data.items():
        if isinstance(value,dict):
            print(f"\033[1;3;36m Group: {key}\033[0m")
            time.sleep(1)
            audit(value)
            print()
            print(f"\033[1;3;35m Returned To Group: {key}\033[0m")
            time.sleep(1)
        elif key == "tls" and  value == "Allow":
            print(f"\033[1;3;32m {key}:  Safe Security Settings\033[0m")
            time.sleep(1)
        elif value == "Allow":
            print(f"\033[1;3;4;32m Safe Settings -> {key}\033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;33m Checking Service: {key} -> {value}\033[0m")
            time.sleep(1)
audit(security)
