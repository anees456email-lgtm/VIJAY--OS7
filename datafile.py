# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m          ===== ​​Network Audit.py  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
data = {"ssh":"Block","https":"Allow","ftp":"Review","Dns":"Block","smtp":"Allow","telnet":"Emergency","Dhcp":"Block"}
def network_auditor(**settings):
    print("\033[1;93m Network Audit...\033[0m")
    time.sleep(1)
    print()
    total_services = len(settings)
    count = 0
    blocked_count = 0
    while count < total_services:
        service = list(settings.keys())[count]
        rule = settings[service]
        print(f"\033[1;3;35m {service} -> {rule}\033[0m")
        time.sleep(1)
        if rule == "Block":
            print(f"\033[1;3;31m {service}: Access Blocked\033[0m")
            time.sleep(1)
            blocked_count += 1
        elif rule == "Allow":
            print(f"\033[1;3;32m {service}: Access Allowed\033[0m")
            time.sleep(1)
        elif rule == "Emergency":
            print("\033[1;3;4;31m STOP CONDITION FOUND\033[0m")
            time.sleep(1)
            count += 1
            break
        else:
            print(f"\033[1;3;33m {service}: Needs Review\033[0m")
            time.sleep(1)
        count += 1
    print()
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
    print(f"\033[1;96m Total Services: {total_services}\033[0m")
    time.sleep(1)
    print(f"\033[1;3;36m Processed Service: {count}\033[0m")
    time.sleep(1)
    print(f"\033[1;3;4;36m Total Blocked Service: {blocked_count}\033[0m")
    time.sleep(1)
    print("\033[1;3;37m Audit Status: INTERRUPTED\033[0m")
    time.sleep(1)
network_auditor(**data)
