import time
from pathlib import Path
count = 1
file_count = 0
directory_count = 0
target_path = Path(input("Enter path: "))
if target_path.exists():
    print(f"\033[1;92m {target_path}: Path Exists\033[0m")
    time.sleep(1)

    if target_path.is_dir():
        print("\033[1;92m Directory verified\033[0m")
        time.sleep(0.05)

        for item in target_path.iterdir():
            print()
            print(f"\033[1;93m {count}:  Item -> {item}\033[0m")
            time.sleep(0.05)
            count += 1

            if item.is_file():
                print(f"\033[1;91m File: {item.name}\033[0m")
                time.sleep(0.05)
                file_count += 1
            else:
                print(f"\033[1;94m Directory\033[0m")
                time.sleep(0.05)
                directory_count += 1
        print("\033[1;96m" + "━" *50 + "\033[0m")
        time.sleep(0.05)
        print(f"\033[1;95m Total File: [{file_count}]\033[0m")
        time.sleep(0.05)
        print(f"\033[1;95m Total Directory: [{directory_count}]\033[0m")
        time.sleep(0.05)
        print("\033[1;96m" + "━" *50 + "\033[0m")
        time.sleep(0.05)
    else:
        print("\033[1;91m Exists but not a directory\033[0m")
        time.sleep(0.05)
else:
    print("\033[1;3;31m Path not exists\033[0m")
    time.sleep(0.05)

