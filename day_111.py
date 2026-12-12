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
print("\033[1;3;36m        ===== ​​Firewall report.py ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
with open("firewall_report.json","r") as file:
    result = json.load(file)
    print(f"\033[1;93m Firewall Report -> {result}\n {type(result)}\033[0m")
    time.sleep(1)
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
for key,value in result.items():
    print(f"\033[1;3;33m {key} -> {value}\033[0m")
    time.sleep(1)
    if value == True:
        print(f"\033[1;3;32m System Status: {key} is {value}\033[0m")
        time.sleep(1)
    elif key == "alert" and value == False:
        print("\033[1;3;31m No Alert Detected\033[0m")
        time.sleep(1)
    else:
        print(f"\033[1;3;35m Normal Settings -> {key}\033[0m")
        time.sleep(1)
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
