# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m            ===== ​​​port_risk.py ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
targets = {}
total_scans = 0
def check_risk(*ports):
    global total_scans
    total_scans += 1
    if 21 in ports or 23 in ports:
        time.sleep(1)
        return "\033[1;3;31m High\033[0m"
    elif 22 in ports or 80 in ports:
        time.sleep(1)
        return "\033[1;3;33m Medium\033[0m"
    else:
        time.sleep(1)
        return "\033[1;3;32m Low\033[0m"
def target_info(ip,*ports,**info):
    risk = check_risk(*ports)
    print(f"\033[1;3;36m {risk}\033[0m")
    time.sleep(1)
    targets[ip] = {"ports":ports,"risk":risk,"info":info}
target_info("127.0.0.1",80,21,os="Linux")
def deep_view(data):
    for key,value in data.items():
        if isinstance(value,dict):
            print("\033[1;96m" + "—" *50 + "\033[0m")
            time.sleep(1)
            print(f"\033[1;3;33m Checking -> {key}\033[0m")
            time.sleep(1)
            deep_view(value)
        else:
            print(f"\033[1;3;31m {key} -> {value}\033[0m")
            time.sleep(1)
target_info("192.168.1.1",443,os="Windows")
deep_view(targets)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(1)
print(f"\033[1;3;35m Total Scans: {total_scans}\033[0m")
time.sleep(1)
