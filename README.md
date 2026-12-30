# SSH Log File Analyzer with AI Triage

A Python security log analyzer that parses Linux OpenSSH authentication logs, flags potential brute-force IPs in a local SQLite database, and generates optional plain-English triage reports using the Gemini API (output to the terminal, PDF, or both).

## Features:
- **Log Parsing:** Exract failed SSH login events testes against a LogHub example file (`OpenSSH_2k.log`)
- **Threshold Manipulation:** The program flags IP address that can be changed by the creator.
- **SQLite integration:** Stores the parsed events and identified IPs into a local database
- **AI powered integrated reports:** Integrated Gemini to give extra anaylsis and nextsteps based on the database using a gemini API key.
- **Report Flexibility:** The Gemini report can be output in the users choice with an actual PDF report or directly into the terminal.
## Setup and Usage
1. **Clone the repository:**
```bash
   git clone https://github.com/VictorKarapunarly/log-file-analyzer.git
   cd log-file-analyzer
```
2. **Install dependcies:**
``` bash
pip install -r requirements.txt
```
3. **Configure your API key:**

Copy `.env.example` to `.env` and add your free Gemini API key from Google AI Studio
```text 
GEMINI_API_KEY=your_gemini_api_key_here
```
4. **Run the Analyzer:**
``` bash
python src/main.py
```
## Project Structure:

```text
log-file-analyzer/
├── data/
│   └── OpenSSH_2k.log
├── src/
│   ├── main.py          # Entry point and pipeline orchestration
│   ├── parser.py        # Regex-based SSH log parser
│   ├── analyzer.py      # Failed-attempt counting and IP flagging
│   ├── database.py      # SQLite schema and persistence helpers
│   └── ai_analyzer.py   # Gemini API integration and PDF report export
├── .env.example         # Placeholder environment config
├── .gitignore
├── requirements.txt
└── README.md 

