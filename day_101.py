# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print()
print("\033[1;3;36m          ===== ​​Server auditor.py  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[0m")
print()
def server_audit(**servers):
    print("\033[1;93m Servers Auditing...\033[0m")
    time.sleep(1)
    total_entries = len(servers)
    risk_port = 0
    for p,ports in servers.items():
        print()
        if not ports:
            print(f"\033[1;96m No port to scan server -> {p}\033[0m")
            time.sleep(1)
            continue
        print(f"\033[1;3;33m Server: {p} \033[0m")
        time.sleep(1)
        print()
        for port in ports:
            print(f"\033[1;3;35m Port: {port}\033[0m")
            time.sleep(1)
            if port == 21 or port == 23:
                print(f"\033[1;3;31m Port: {port} High Risk\033[0m")
                time.sleep(1)
                risk_port += 1
            elif port == 22:
                print(f"\033[1;3;34m Port: {port} Warning!\033[0m")
                time.sleep(1)
                risk_port += 1
            else:
                print(f"\033[1;3;37m  Port -> {port} Safe\033[0m")
                time.sleep(1)
            print("\033[1;90m" + "—" *50 + "\033[0m")
            time.sleep(1)
    print(f"\033[1;3;4;35m Total Entries: {total_entries}\033[0m")
    time.sleep(1)
    print(f"\033[1;3;36m Total Risk Port: {risk_port}\033[0m")
    time.sleep(1)
    print("\033[1;96m" + "=" *50 + "\033[0m")
    time.sleep(1)
server_audit(test=[],web=[80,443,21],db=[22,3306],old_srv=[23,8080])
