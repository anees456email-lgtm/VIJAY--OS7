# this script does not target any real systems and was created solely for educational purposes.
import time
import os
import json
#os.system("clear")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print()
print("\033[1;3;36m           ===== ​​​json_relay.py ======  ")
time.sleep(1)
print("\033[0m")
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[1;96m" + "—"*50)
time.sleep(1)
print("\033[0m")
print()
scan_data = {"target":"192.168.1.50","open_ports":[22,80,443],"is_vulnerable":True,"notes":None}
def send_data(data):
    result_1 = json.dumps(data)
    print(f"\033[1;92m Result 1 {result_1} -> {type(result_1)}\033[0m")
    time.sleep(1)
    print("\033[1;96m" + "—" *50 + "\033[0m")
    time.sleep(1)
    return result_1
def receive_data(payload):
    result_2 = json.loads(payload)
    print(f"\033[1;95m Result 2: -> {result_2} -> {type(result_2)}\033[0m")
    time.sleep(1)
packed = send_data(scan_data)
receive_data(packed)
