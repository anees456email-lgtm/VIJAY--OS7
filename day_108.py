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
print("\033[1;3;36m        ===== ​​​Mini Network Monitor ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
#random.seed(1)
delivered = 0
dropped = 0
def ping_checker():
    global delivered,dropped
    for i in range(1,5):
        print(f"\033[1;3;35m Check: -> {random.randint(1,10)}\033[0m")
        time.sleep(1)
        port = random.randrange(20,101,10)
        if port == 80:
            print(f"\033[1;3;32m Port: {port} -> Web Port\033[0m")
            time.sleep(1)
        elif port < 50:
            print(f"\033[1;3;34m Port: {port} -> System Port\033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;33m Port: {port} >> General Port\033[0m")
            time.sleep(1)
        ping = random.randint(10,200)
        if ping < 60:
            print(f"\033[1;3;32m Ping: {ping}ms fast ping\033[0m")
            time.sleep(1)
        elif ping <= 130:
            print(f"\033[1;3;33m Ping: {ping}ms Normal ping\033[0m")
            time.sleep(1)
        else:
            print(f"\033[1;3;34m Ping: {ping}ms Slow ping\033[0m")
            time.sleep(1)
        chance = random.random()
        if chance < 0.3:
            print(f"\033[1;3;31m  {chance:.0%} Dropped\033[0m")
            time.sleep(1)
            dropped += 1
        else:
            print(f"\033[1;3;32m  {chance:.0%} Delivered\033[0m")
            time.sleep(1)
            delivered += 1
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
    print(f"\033[1;3;36m Total Dropped Packet -> {dropped}\033[0m")
    time.sleep(1)
    print(f"\033[1;3;36m Total Delivered -> {delivered}\033[0m")
    time.sleep(1)
ping_checker()
