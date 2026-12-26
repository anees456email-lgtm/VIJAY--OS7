import csv
import time
with open("ports.csv","r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(f"\033[1;93m {row}\033[0m")
        time.sleep(0.05)
    print(f"\033[1;92m {type(row)}\033[0m")
    time.sleep(0.05)
