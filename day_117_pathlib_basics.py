# this script does not target any real systems and was created solely for educational purposes.
import time
import os
from pathlib import Path
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m         ===== ​​​path_inspector.py ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()

report = Path("security_report.json")
print(f"\033[1;92m {report}\033[0m")
time.sleep(1)

print(f"\033[1;93m {type(report)}\033[0m")
time.sleep(1)

location = Path("/data/data/com.termux/files/home/recon.py")
print(f"\033[1;3;32m {location}\033[0m")
time.sleep(1)

location = Path("/data/data/com.termux/files/home")
print(f"\033[1;3;33m {location.parent.parent.parent}\033[0m")
time.sleep(1)

report = Path("ports.txt")
print(f"\033[1;3;35m {report.suffix}\n {report.name}\033[0m")
time.sleep(1)
