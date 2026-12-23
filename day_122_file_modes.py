import time

with open("scan_log.txt","w") as file:
   file.write ("=== Recon log  ===\n")

entries = ["port 22 - open", "port 23 - closed", "port 80 - open", "port 443 - open"]
with open("scan_log.txt","a") as log:
    for entry in entries:
        log.write(f"{entry} {time.ctime()}\n")
        print(f"\033[1;93m {entry}\033[0m")
        time.sleep(0.5)

with open("scan_log.txt","r") as log_file:

    for data in log_file:
        print(f"\033[1;96m {data.strip()}\033[0m")
        time.sleep(0.05)
        if "open" in data:
            print(f"\033[1;91m Risky: {data.strip()}\033[0m")
            time.sleep(0.05)
        elif "closed" in data:
            print(f"\033[1;92m Safe: {data.strip()}\033[0m")
            time.sleep(0.05)


