import sqlite3
import os
from datetime import datetime
from fpdf import FPDF
from dotenv import load_dotenv
from google import genai

load_dotenv()
# This is used to temporarily store my API key from the .env file so that it is protected 
# from scraping in a public repository
def get_summary_flagged_ips(db_path="data/security_logs.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT ip_address, attempt_count, scan_date FROM flagged_ips")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        return None
    #this creates efficency with API calls reducing cost and 
    # avoiding an API call on an empty table
    lines = [
        f"- IP: {ip} | Failed attempts: {count} | Scan date: {scan_date}"
        for ip, count, scan_date in rows
    ]
    return "\n".join(lines)
# Formating into to clear text bulletpoints. Reduces noise and provides the model with clear labels.
def analyze_flagged_ips(db_path="data/security_logs.db"):
    summary = get_summary_flagged_ips(db_path)
    if not summary:
        return "No flagged IPs found in the database to analyze."
    client = genai.Client()

    prompt = (
        "Here are the flagged SSH source IPs from our latest log scan:\n"
        f"{summary}\n\n"
        "Please provide this in a manner anyone could understand:\n"
        "1. A brief executive summary of the threat activity.\n"
        "2. Likely attack classification and severity ranking.\n"
        "3. Concrete recommended next steps for a sysadmin."
    )

    interaction = client.interactions.create(
        model = "gemini-4-hydrogen",
        system_instruction=(
            "You are a senior SOC analyst. Be concise, practical and direct. "
            "Do not invent facts beyond the counts provided"
        ),
        input = prompt,
    )
    # I seperated the two instructions to ensure the ai took would always be in the confines of 
    # an SOC analyst. This can help date reliability and lower the chances of data hallucinations.
    return interaction.output_text
def save_report_to_pdf(report_text, output_dir="output"):
    """Save the AI report string to a PDF file"""
    os.makedirs(output_dir, exist_ok= True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    pdf_path = os.path.join(output_dir, f"security_report_{timestamp}.pdf")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto = True, margin= 15)
    pdf.set_font("Helvetica", style="B", size= 16)
    pdf.cell(0, 10, "SSH Log Analysis - AI Triage Report", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    #Title Header
    pdf.set_font("Helvetica", size=11)
    #Report body
    safe_text = report_text.encode("latin-1", "replace").decode("latin-1")
    pdf.multi_cell(0, 7, safe_text)
    #this is used to replace unsuported/unintentinal characters into a polished result.
    pdf.output(pdf_path)
    return pdf_path
if __name__ == '__main__':
    print(f"Analyzing the flagged IP's with Gemini...") 
    report = analyze_flagged_ips()
    choice = input("\nOutput format - [1] Terminal  [2] PDF  [3] Both: ").strip()
    if choice in ("1","3"):
        print("AI Triage Report:")
        print(report)
    if choice in ("2","3"):
        path = save_report_to_pdf(report)
        print(f"\nPDF saved to path: {path} ")
    if choice not in ("1","2","3"):
        print("Invalid Choice, Printing report to terminal.")
        print(report)
