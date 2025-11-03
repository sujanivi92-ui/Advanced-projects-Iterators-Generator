def filter_log_entries(filename):
    """Yield only 'ERROR' or 'WARNING' lines from log file."""
    with open(filename, "r") as file:
        for line in file:
            if "ERROR" in line or "WARNING" in line:
                yield line.strip()

# Create sample log file
with open("app_log.txt", "w") as f:
    f.write("""INFO: Server started
ERROR: Database failed
WARNING: Low disk space
INFO: User logged in
ERROR: Timeout error""")

# Using generator
for entry in filter_log_entries("app_log.txt"):
    print(entry)
