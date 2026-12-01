# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m     ===== ​​OS7 CONTROL ROOM | v1.0  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
total_scans = 0
def login_gate():
    username = "bs007"
    secret_pin = 7777
    count = 1
    print("\033[1;3;33m Main Gate...\033[0m")
    time.sleep(1)
    while count <= 3:
        user = input("Enter username: ")
        secret = int(input("Enter secret pin: "))
        if user == username and secret == secret_pin:
            print(f"\033[1;3;32m Access Granted\033[0m")
            time.sleep(1)
            return True
        else:
            print(f"\033[1;3;31m Access Decline: {count}/3\033[0m")
            time.sleep(1)
            count += 1
    print("\033[1;3;41m SYSTEM LOCKED\033[0m")
    time.sleep(1)
    return False

def port_scanner(start_port,end_port):
    global total_scans
    total_scans += 1
    risk_port = 0
    for port in range(start_port,end_port+1):
        if port == 21:
            print(f"\033[1;3;31m Port: {port} ftp Risk\033[0m")
            time.sleep(1)
            risk_port += 1
        elif port == 22:
            print(f"\033[1;3;33m Port: {port} → SSH Alert\033[0m")
            time.sleep(1)
            risk_port += 1
        elif port == 80:
            print(f"\033[1;91m Port: {port} HTTP Unsafe\033[0m")
            time.sleep(1)
            risk_port += 1
        elif port == 443:
            print(f"\033[1;3;32m Port: {port} -> Safe \033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;35m Normal Port: {port}\033[0m")
            time.sleep(0.01)
    print(f"\033[1;3;36m Total Risk Port: {risk_port}\033[0m")
    return risk_port

def ip_checker(*ips):
    global total_scans
    total_scans += 1
    bad_ips = 0
    for ip in ips:
        if ip == "127.0.0.1":
            print(f"\033[1;3;32m Local Host -> {ip} Safe\033[0m")
            time.sleep(1)
        elif ip == "192.168.1.1":
            print(f"\033[1;3;33m Local Network >> {ip}\033[0m")
            time.sleep(1)
        elif ip == "45.33.32.156":
            print(f"\033[1;3;31m Black listed Ip --> {ip}\033[0m")
            time.sleep(1)
            bad_ips += 1
        else:
            print(f"\033[1;3;36m Normal Ip: {ip}\033[0m")
            time.sleep(1)
    print(f"\033[1;95m Total Bad Ips: {bad_ips}\033[0m")
    time.sleep(1)
    return bad_ips

security_data = {"firewall":"on","ssl":"on","Antivirus":"on","Two_factor":"off","Auto_update":"off"}
def security_auditor(**settings):
    global total_scans
    total_scans += 1
    safe_setting = 0
    unsafe_settings = 0
    total_entries = len(settings)
    for key,value in settings.items():
        if key == "firewall" and value == "on":
            print(f"\033[1;3;32m {key}: Is Safe Setting\033[0m")
            time.sleep(1)
            safe_setting += 1
        elif key == "ssl" and value == "on":
            print(f"\033[1;92m {key}: Safe Setting\033[0m")
            time.sleep(1)
            safe_setting += 1
        elif key == "Antivirus" and value == "on":
            print(f"\033[1;3;32m {key} -> Safe Setting\033[0m")
            time.sleep(1)
            safe_setting += 1
        else:
            print(f"\033[1;3;31m Unsafe Settings -> {key}\033[0m")
            time.sleep(1)
            unsafe_settings += 1
    print(f"\033[1;3;36m Total Safe Settings: {safe_setting}\033[0m")
    time.sleep(1)
    print(f"\033[1;3;33m Total Unsafe Settings: {unsafe_settings}\033[0m")
    time.sleep(1)
    score = int((safe_setting/total_entries)*100)
    print(f"\033[1;3;36m Score: {score}%\033[0m")
    time.sleep(1)
    return safe_setting,unsafe_settings,score

def control_room():
    print("\033[1;3;33m CONTROL ROOM CENTER...\033[0m")
    time.sleep(1)
    port_result = 0
    b = 0
    safe = 0
    unsafe = 0
    score = 0
    while True:
        print("\033[1;93m[1] port_scanner,[2] ip_checker,[3] security_auditor,[4] Exit:\033[0m")
        choice = int(input("Enter choice: "))
        if choice == 1:
            y = int(input("Start port: "))
            z = int(input("End port: "))
            port_result = port_scanner(y,z)
        elif choice == 2:
            b = ip_checker("127.0.0.1","192.168.1.1","45.33.32.156","8.8.8.8")
        elif choice == 3:
            safe,unsafe,score = security_auditor(**security_data)
        elif choice == 4:
            print("\033[1;96m" + "━" *60 + "\033[0m")
            time.sleep(1)
            print(f"\033[1;92m Total Scans -> {total_scans}\033[0m")
            time.sleep(1)
            print(f"\033[1;93m Port Result -> {port_result}\033[0m")
            time.sleep(1)
            print(f"\033[1;94m Bad Ips -> {b}\033[0m")
            time.sleep(1)
            print(f"\033[1;95m Safe Setting -> {safe}\033[0m")
            time.sleep(1)
            print(f"\033[1;96m Unsafe Setting -> {unsafe}\033[0m")
            time.sleep(1)
            print(f"\033[1;3;37m Score -> {score}%\033[0m")
            time.sleep(1)
            print("\033[1;3;36m SYSTEM SHUTDOWN...\033[0m")
            time.sleep(1)
            break
        else:
            print("\033[1;3;31m Invalid Choice\033[0m")
            time.sleep(1)
    print("\033[1;96m" + "━" *60 + "\033[0m")
    time.sleep(1)
if login_gate():
    control_room()
