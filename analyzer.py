
import re
import pandas as pd

# Step 1: Read the SSH log file
log_file = "OpenSSH_2k.log"

failed_ips = []

with open(log_file, "r", encoding="utf-8", errors="ignore") as file:
    for line in file:

        # Step 2: Find failed login attempts
        if "Failed password" in line:

            # Step 3: Extract the IP address
            match = re.search(r"from (\d{1,3}(?:\.\d{1,3}){3})", line)

            if match:
                ip = match.group(1)
                failed_ips.append(ip)

# Step 4: Create a Pandas DataFrame
df = pd.DataFrame(failed_ips, columns=["IP Address"])

# Step 5: Count failed attempts per IP
ip_counts = df["IP Address"].value_counts()

# Step 6: Display the top 10 IP addresses
print("\nTop 10 IP addresses with failed login attempts:")
print(ip_counts.head(10))

# Step 7: Save the results to CSV
ip_counts.head(10).to_csv("top_ips.csv", header=["Failed Attempts"])

print("\nAnalysis complete! Results saved to top_ips.csv")
