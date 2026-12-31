port = [22, 80, 8080, 3306, 21]
total_port = len(port)
assert len(port) == 5
breakpoint()
print(f"\033[1;93m Total port: [{total_port}]\033[0m\n")
print("\033[1;92m Port count test passed\033[0m")
