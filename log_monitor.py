# Cyber-Log-Monitor: Automated Threat Detection Tool
def scan_logs(file_path):
    failed_count = 0
    with open(file_path, "r") as logs:
        for line in logs:
            if "FAILED" in line:
                failed_count += 1
    
    print(f"Analysis Complete. Found {failed_count} failed login attempts.")
    
    if failed_count > 3:
        print("ALERT: Brute-Force Attack Pattern Detected!")

scan_logs("auth_logs.txt")
