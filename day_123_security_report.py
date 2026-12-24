import time
import random
records = ["port 22 SSH [open]", "port 80 HTTP [open]", "port 443 HTTPS [open]", "firewall active"]
with open("Security_report","w") as file:
    file.write("=== port checker ===\n")

with open("Security_report","a") as f:
    for record in records:
        f.write(record + "," + time.ctime() + "\n")
        print(f"\033[1;93m {record}: {time.ctime()}\033[0m")
        time.sleep(random.uniform(0.5,0.05))

with open("Security_report","r") as i:
    data = i.read()
    print(f"\033[1;92m {data} {type(data)}\n \033[0m")
    time.sleep(0.05)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(0.05)
print("\033[1;95m Scan Completed\033[0m")
time.sleep(0.05)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(0.05)
