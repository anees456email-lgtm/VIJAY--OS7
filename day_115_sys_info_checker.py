# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import sys
import random
#os.system("clear")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print()
print("\033[1;3;36m            ===== ​sys_info.py  ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[1;96m" + "━"*50)
time.sleep(1)
print("\033[0m")
print()
while True:
    print("\033[1;93m [1] python information,[2] os info,[3] Module search path,[4] Exit\033[0m")
    time.sleep(random.uniform(1,0.5))
    choice = input("Enter choice: ")
    if choice == "1":
        print(f"\033[1;94m {sys.version}\033[0m")
        time.sleep(random.uniform(1,0.5))
    elif choice == "2":
        print(f"\033[1;96m {sys.platform}\033[0m")
        time.sleep(random.uniform(1,0.5))
    elif choice == "3":
        for path in sys.path:
            print(f"\033[1;92m {path}\033[0m")
            time.sleep(random.uniform(1,0.5))
    elif choice == "4":
        print("\033[1;3;35m Exiting...\033[0m")
        time.sleep(random.uniform(1,0.5))
        break
    else:
        print("\033[1;3;31m Invalid command\033[0m")
        time.sleep(random.uniform(1,0.5))
    print("\033[1;96m" + "━" *50 + "\033[0m")
    time.sleep(random.uniform(1,0.5))
