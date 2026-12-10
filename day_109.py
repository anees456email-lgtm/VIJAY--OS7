# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import random
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m   ===== ​​​Smart Firewall & Attack Simulator  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
blocked = 0
missed = 0
def run_simulator():
    global blocked,missed
    ips = ["192.168.1.40","192.168.1.10","127.0.0.1","192.168.1.30","192.168.20.50",]
    random.shuffle(ips)
    print(f"\033[1;93m {ips}\033[0m")
    time.sleep(1)
    targets = random.sample(ips,k=3)
    print(f"\033[1;3;31m {targets}\033[0m")
    time.sleep(1)
    attack_list = ["SQLi","XSS","port_scan","Brute_force","Normal"]
    ports = [21,22,80,443,3306]
    for p in targets:
        print(f"\033[1;3;35m Scanning Target ip -> {p}\033[0m")
        time.sleep(random.uniform(0.3, 1.0))
        attack = random.choice(attack_list)
        print(f"\033[1;3;33m Attack {attack}\033[0m")
        time.sleep(1)
        target_ports = random.choices(ports,k=2)
        print(f"\033[1;93m Ports -> {target_ports}\033[0m")
        time.sleep(1)
        risk = random.randint(1,100)
        print(f"\033[1;94m Score {risk}\033[0m")
        time.sleep(1)
        packet_size = random.randrange(100,1001,100)
        print(f"\033[1;94m Packet Size {packet_size} bytes\033[0m")
        time.sleep(1)
        latency = round(random.uniform(0.5,5.0),2)
        print(f"\033[1;93m Latency -> {latency}ms\033[0m")
        stealth = round(random.random(),2)
        print(f"\033[1;93m {stealth}\033[0m")
        time.sleep(1)
        if attack in ["SQLi","Brute_force"] or risk >= 75:
            print(f"\033[1;3;31m Attack! {attack} Critical\033[0m")
            time.sleep(1)
        elif risk >= 40:
            print(f"\033[1;3;41m Risk Score: {risk}\033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;32m Risk Score -> {risk} Low\033[0m")
            time.sleep(1)
        if stealth < 0.3:
            print("\033[1;3;32m MISSED! Alert Bypassed!\033[0m")
            time.sleep(1)
            missed += 1
        else:
            print(f"\033[1;3;31m Stealth: {stealth} Blocked\033[0m")
            time.sleep(1)
            blocked += 1
        print("\033[1;96m" + "—" *50 + "\033[0m")
        time.sleep(1)
    print(f"\033[1;3;35m Total Missed: [{missed}]\033[0m")
    time.sleep(1)
    print(f"\033[1;3;35m Total Blocked: [{blocked}]\033[0m")
    time.sleep(1)
run_simulator()
