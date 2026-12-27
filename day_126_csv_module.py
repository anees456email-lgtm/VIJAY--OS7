import csv
import time

scan_record = {"ip":"192.168.1.1", "port":"22", "service":"SSH", "status":"open", "firewall":"Active", "os":"Linux"}
column_names = ["ip", "port", "service", "status", "firewall", "os"]

with open("final_csv_report","w",newline="") as f:
    csv_writer = csv.DictWriter(f, fieldnames = column_names)
    csv_writer.writeheader()
    csv_writer.writerow(scan_record)

    for key,value in scan_record.items():
        print(f"\033[1;93m {key} -> {value}\033[0m")
        time.sleep(0.05)
























