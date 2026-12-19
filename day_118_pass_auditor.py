# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import random
os.system("clear")
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print()
print("\033[1;3;36m   ===== ​​​Password Strength & Leak Checker ======  ")
time.sleep(random.uniform(0.5,1))
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[0m")
print()

leaked = ["123456","password","admin123","qwerty","1111"]
while True:
    print("\033[1;93m [1] check /  [2] Exit\033[0m")
    time.sleep(random.uniform(0.5,1))
    choice = input("Enter choice: ")
    if choice == "1":
        password = input("Enter password: ")
        if password in leaked:
            print("\033[1;3;31m Critical (common password)\033[0m")
            time.sleep(random.uniform(0.5,1))
        elif len(password) < 8:
            print("\033[1;3;33m Weak (Too short)\033[0m")
            time.sleep(random.uniform(0.5,1))
        else:
            print("\033[1;3;32m Acceptable\033[0m")
            time.sleep(random.uniform(0.5,1))
    elif choice == "2":
        print("\033[1;3;35m Exiting\033[0m")
        time.sleep(random.uniform(0.5,1))
        break
    else:
        print("\033[1;3;31m Invalid choice\033[0m")
        time.sleep(random.uniform(0.5,1))


