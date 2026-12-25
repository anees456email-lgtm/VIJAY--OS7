import time
import random
words = ["admin", "root", "cyber", "kali", "user"]
symbols = ["@", "#", "!", "_", "$", "()",]
for num in range(1,11):
    p =  random.choice(words)
    s = random.choice(symbols)
    i = random.randint(10,99)
    print(f"\033[1;93m {num}  {p}{s}{i}\n\033[0m")
    time.sleep(0.5)
