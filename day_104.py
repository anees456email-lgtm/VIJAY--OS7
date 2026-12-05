# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m     ===== ​​Recursive Security Auditor  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
key_no = 0
string_no = 0
def security_audit(data):
    global key_no,string_no
    for key,value in data.items():
        key_no += 1
        print(f"\033[1;3;32m Checking:  {key}\033[0m")
        time.sleep(1)
        if isinstance(value,dict):
            security_audit(value)
        else:
            string_no += 1
            print(f"\033[1;3;31m Status -> {value}\033[0m")
            time.sleep(1)
security = {"Core":{"Firewall":{"HTTPS":"ALLOW","FTP":"BLOCK"}},"NETWORK":{"VPN":"ALLOW","SSH":"REVIEW"},"Cloud":{"Storge":"RESTRICTED"}}
security_audit(security)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(1)
print(f"\033[1;3;35m Total Keys -> {key_no}\033[0m")
time.sleep(1)
print(f"\033[1;3;36m Total String Values -> {string_no}\033[0m")
time.sleep(1)

