from pathlib import Path
folder = Path("recon_box")
folder.mkdir(exist_ok=True)

raw_file = folder/"raw_scan.tmp"
junk_file = folder/"junk_tmp"
final_file = folder/"final_report.txt"

junk_file.write_text ("\n tmp_cache")
raw_file.write_text("os: Linux \n firewall: Active")

if raw_file.exists():
    raw_file.rename(final_file)

if junk_file.exists():
    junk_file.unlink()
print(f"\033[1;92m {final_file.read_text()}\033[0m")

