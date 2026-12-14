# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print()
print("\033[1;3;36m          ===== ​​​Dict Updater ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[0m")
print()
os7_report = {"tool_name":"os7_network","port":443,"firewall_status":True,"alert":False}
print("\033[1;95m" + "━" *50 + "\033[0m")
time.sleep(1)
del os7_report["alert"]
del os7_report["tool_name"]
os7_report["port"] = 8080
os7_report["firewall_status"] = False
os7_report["last_scan"] = "Successful"
print(f"\033[1;93m Data -> {os7_report}\033[0m")
time.sleep(1)
os7_report["threat_level"] = "High"
os7_report["attempts"] = 5
os7_report["system_online"] = True
for key,value in os7_report.items():
    print()
    print(f"\033[1;3;32m {key} -> {value}\033[0m")
    time.sleep(1)
print("\033[1;95m" + "━" *50 + "\033[0m")
time.sleep(1)
