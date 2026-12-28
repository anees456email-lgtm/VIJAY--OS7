import time
raw_ports = ["22", "80", "http", "", "443", "err", "3306"]
valid_ports = []
bad_entries = []
total_checked = 0
for item in raw_ports:
    try:
        port = int(item)
        valid_ports.append(port)

    except ValueError as e:
        bad_entries.append(item)
        print(f"\033[1;95m {item} -> {e}\033[0m")
        time.sleep(0.5)

    finally:
        total_checked += 1

print("\033[1;93m" + "—" *50 + "\033[0m")
time.sleep(0.05)
print(f"\033[1;96m  Valid Ports -> {valid_ports}\033[0m")
time.sleep(0.05)
print(f"\033[1;96m  Bad Entries -> {bad_entries}\033[0m")
time.sleep(0.05)
print(f"\033[1;96m  Total Checked -> {total_checked}\033[0m")
time.sleep(0.05)
print("\033[1;93m" + "—" *50 + "\033[0m")
time.sleep(0.05)
