from parser import parse_failed_attempts
from analyzer import analyze_failed_attempts
from reporter import export_csv
from database import init_db, save_failed_event, save_flagged_ip
from ai_analyzer import analyze_flagged_ips, save_report_to_pdf
def main():
    init_db()
    events = parse_failed_attempts("data/OpenSSH_2k.log")
    save_failed_event(events)
    for timestamp, user, ip in events:
        print(f"Timestamp: {timestamp}, User: {user}, IP: {ip}")
    flagged_ips = analyze_failed_attempts(events, threshold=2)
    save_flagged_ip(flagged_ips)
    for ip, count in flagged_ips.items():
        print(f"Suspicious IP: {ip}, Count: {count}")
    export_csv(flagged_ips, "output/incident_report.csv")
    run_ai = input("\nRun AI triage analysis on flagged IPs? (y/n): ").strip().lower()
    if run_ai == "y":
        print("Analyzing flagged IPs with Gemini...")
        report = analyze_flagged_ips()

        choice = input("\nOutput format - [1] Terminal  [2] PDF  [3] Both: ").strip()
        if choice in ("1", "3"):
            print("\nAI Triage Report:")
            print(report)
        if choice in ("2", "3"):
            path = save_report_to_pdf(report)
            print(f"\nPDF saved to path: {path}")
        if choice not in ("1", "2", "3"):
            print("\nInvalid choice. Printing report to terminal.")
            print(report)

if __name__ == "__main__":
    main()