# Step 3 - Linux Part A (Basic Commands)

## Commands Practiced
- `mkdir -p linux_day1/notes` - Creating nested folders
- `touch target.txt info.txt` - Creating multiple empty files at once
- `echo 127.0.0.1 > target.txt` - Writing text to a file (overwriting existing content)
- `echo 192.168.1.1 >> target.txt` - Appending data (preserving existing content)
- `echo "Linux Day 1" > info.txt` - Writing a title to a text file
- `cat -n target.txt info.txt` - Reading both files simultaneously with line numbers

## Key Takeaways
- Running `cd notes` directly to access a subfolder results in an error; the full path (`cd linux_day1/notes`) must be provided.
- Standard Linux convention: Flags (e.g., `-n`) should be placed immediately after the command.
