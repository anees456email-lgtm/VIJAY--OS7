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
print("\033[1;3;36m             ===== ​​​recorn report ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()

def save_scan(filename, **data):
    risky = []
    for p in data["ports"]:
        if p == 21 or p == 22:
            risky.append(p)

    data["risky_ports"] = risky
    time.sleep(1)
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print("\033[1;95m" + "━" *50 + "\033[0m")
    time.sleep(1)
    print(f"\033[1;3;33m Saved! Risky ports found -> {risky}\033[0m")
    time.sleep(1)
    print("\033[1;95m" + "━" *50 + "\033[0m")
    time.sleep(1)

save_scan("recon.json", target="192.168.1.15", ports=[21, 22, 80, 443])
