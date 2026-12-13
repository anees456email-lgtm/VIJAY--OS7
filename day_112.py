# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import json
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m     ===== ​​​Scan Report Analyzer ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
with open("scan_report.json","r") as file:
    data = json.load(file)
for port in data ["open_ports"]:
    if port == 21 or port == 22 or port == 3306:
        print(f"\033[1;3;31m Port -> {port}: HIGH RISK Check service\033[0m")
        time.sleep(1)
    else:
        print(f"\033[1;3;33m Port -> {port}: NORMAL Web standard\033[0m")
        time.sleep(1)
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
print(f"\033[1;3;32m {type(data)}\033[0m")
time.sleep(1)
