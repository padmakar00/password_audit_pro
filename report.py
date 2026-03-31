# core/report.py

def save_report(results):
    with open("output/report.txt", "w") as f:
        f.write("=== PASSWORD AUDIT REPORT ===\n\n")

        for user, data in results.items():
            f.write(f"[+] User: {user}\n")
            if data:
                f.write(f"    Password: {data['password']}\n")
                f.write(f"    Attempts: {data['attempts']}\n")
                f.write(f"    Time: {data['time']} sec\n")
                f.write(f"    Hash Type: {data['hash_type']}\n")
            else:
                f.write("    Status: Not cracked\n")

            f.write("\n")