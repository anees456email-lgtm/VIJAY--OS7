# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m     ===== ​​Network security auditor.py  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
def network_auditor(**settings):
    print("\033[1;3;37m Network Auditing...\033[0m")
    time.sleep(1)
    print()
    for group,services in settings.items():
        print(f"\033[1;3;33m Group: {group}\033[0m")
        time.sleep(1)
        print()
        for service,rule in services.items():
            if rule == "Block":
                print(f"\033[1;3;41m {service} -> Service Blocked\033[0m")
                time.sleep(1)
            elif rule == "Allow":
                print(f"\033[1;3;32m {service} -> Service Allowed\033[0m")
                time.sleep(1)
            else:
                print(f"\033[1;3;34m {service} Manual Review Required\033[0m")
                time.sleep(1)
        print("\033[1;96m" + "—" *50 + "\033[0m")
        time.sleep(1)
    print("\033[1;3;35m AUDIT COMPLETE\033[0m")
    time.sleep(1)
network_auditor(firewall={"ssh":"Block","ftp":"Review"},web={"https":"Allow","Dns":"Block"},Database={"mysql":"Block","postgres":"Allow"})
