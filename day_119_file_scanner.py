# this script does not target any real systems and was created solely for educational purposes.
import time
import random
from pathlib import Path
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print()
print("\033[1;3;36m       ===== ​​​Sensitive Path Triage ======  ")
time.sleep(random.uniform(0.5,1))
print("\033[0m")
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[1;96m" + "━"*50)
time.sleep(random.uniform(0.5,1))
print("\033[0m")
print()

flagged = 0
discovered_paths = ["/www/index.html","/backups/db.sql","/config/app.conf","/certs/private.key","/assets/logo.png","/old/data.bak"]
risky_ests = [".sql",".conf",".key",".bak"]
for item in discovered_paths:
    p = Path(item)
    if p.suffix in risky_ests:
        print(f"\033[1;3;31m Alert: {p.suffix}\033[0m")
        time.sleep(1)
        flagged += 1
    else:
        print(f"\033[1;3;32m {p.name}: [OK]\033[0m")
        time.sleep(1)
    print("\033[1;94m" + "—" *50 + "\033[0m")
    time.sleep(1)
print("\033[1;96m" + "—" *50 + "\033[0m")
time.sleep(1)
total = len(discovered_paths)
print(f"\033[1;3;33m Total scanned -> {total}\033[0m")
time.sleep(1)
print(f"\033[1;3;35m Total Flagged: [{flagged}]\033[0m")
time.sleep(1)
