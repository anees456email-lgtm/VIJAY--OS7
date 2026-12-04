# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m     ===== ​​OS7 Firewall Guard  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
security = {"SSH":"ALLOW","VPN":"BLOCK","DNS":"ALLOW","HTTPS":"ALLOW","NETWORK":"BLOCK"}
def firewall():
    print("\033[1;3;33m Firewall Checking Started...\033[0m")
    time.sleep(1)
    network()
    print("\033[1;3;35m Firewall Checking Complated\033[0m")
    time.sleep(1)
def network():
    for key,value in security.items():
        print(f"\033[1;3;36m {key} -> {value}\033[0m")
        time.sleep(1)
        if value == "ALLOW":
            print(f"\033[1;3;32m {key}:  Safe Settings\033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;31m {key} -> Unsafe Settings\033[0m")
            time.sleep(1)
firewall()
