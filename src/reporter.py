import csv
# creating a file for easy export of the flagged ip addresses and their counts to a csv file
def export_csv(flagged_ips, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["IP Address", "Count"])
        for ip, count in flagged_ips.items():
            writer.writerow([ip, count])
    