# this script does not target any real systems and was created solely for educational purposes.
import time
import os
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m       ===== ​​​Login Lockout Simulator  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
total_attempts = 0
def hop_trace(target,tries,**opts):
    global total_attempts
    total_attempts += 1
    service = opts.get("service","HTTP")
    port = opts.get("port",80)
    user = opts.get("user","mini")
    print(f"\033[1;3;33m Service >> [{service} | Port -> {port}] | User: {user} | Target -> {target} | Tries  {tries}\033[0m")
    time.sleep(1)
    if tries == 0:
        return "Account Locked"
    return hop_trace(target,tries - 1,**opts)
result = hop_trace("127.0.0.1",2,service="SSH",port=22,user="admin")
print(f"\033[1;3;31m Result  -> {result}\033[0m")
time.sleep(1)
status = hop_trace("test.local",1)
print(f"\033[1;3;31m Status ->  {status}\033[0m")
time.sleep(1)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(1)
print(f"\033[1;3;36m Total Attempts -> {total_attempts}\033[0m")
time.sleep(1)
