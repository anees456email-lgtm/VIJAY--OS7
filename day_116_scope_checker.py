# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import json
import random
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m      ===== ​​​Target Scope Checker CLI ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
in_scope = ["app_test.local","api_test.local","login_test.local"]
logs = []
while True:
    print("\033[1;93m [1] Enter Domain, [2] Exit\033[0m")
    time.sleep(random.uniform(0.5,1))
    choice = input("Enter choice: ")
    if choice == "1":
        domain = input("Enter domain: ")
        if domain in in_scope:
            status = "IN_SCOPE"
            print(f"\033[1;3;32m  {status}\033[0m")
            time.sleep(random.uniform(0.5,1))
        else:
            status ="OUT OF SCOPE"
            print(f"\033[1;3;31m  {status}\033[0m")
            time.sleep(random.uniform(0.5,1))
        record = {"domain":domain,"status":status,"time":time.ctime()}
        logs.append(record)
    elif choice == "2":
        print("\033[1;3;33m Program Exiting...\033[0m")
        time.sleep(random.uniform(0.5,1))
        break
    else:
        print("\033[1;3;31m Invalid choice\033[0m")
        time.sleep(random.uniform(0.5,1))
if os.path.exists("scope_logs.json"):
    print("\033[1;3;35m Updating existing scope log...\033[0m")
    time.sleep(random.uniform(0.7,1))
else:
    print("\033[1;3;34m Creating new scope log...\033[0m")
    time.sleep(random.uniform(0.6,1))
with open("scope_logs.json","w") as file:
    json.dump(logs,file,indent=4)
