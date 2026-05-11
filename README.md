# WhatsApp Market Snapshot PDF Bot

## 1. Project Overview

This project demonstrates a local prototype of a WhatsApp-based market report system, covering market data handling, PDF generation, and WhatsApp Web delivery.

The system follows this workflow:

1. The user runs the program locally.
2. The program retrieves or prepares market data for selected major global stock market indices.
3. A PDF market snapshot report is generated automatically.
4. The user enters a WhatsApp recipient phone number or chat/contact name.
5. The generated PDF is uploaded and sent through WhatsApp Web.

---

## 2. Features

- Retrieves market data for 10 major global market indices.
- Generates a structured PDF market snapshot report.
- Includes the report generation timestamp and user/candidate name in the PDF.
- Supports clearly labelled mock fallback data when live market data is unavailable or rate-limited.
- Sends the generated PDF through WhatsApp Web using Playwright browser automation.
- Accepts either a WhatsApp phone number with country code or a WhatsApp contact/group chat name.

---

## 3. Project Structure

```text
internexercise/
│
├── main.py
├── market_data.py
├── pdf_generator.py
├── whatsapp_sender.py
├── requirements.txt
├── README.md
├── .gitignore
└── market_snapshot.pdf
```

### File Description

- `main.py`: Main entry point of the program. It controls the full workflow, including market data retrieval, PDF generation, and WhatsApp sending.
- `market_data.py`: Retrieves market data using `yfinance`. If live data is unavailable or rate-limited, it uses clearly labelled mock fallback data.
- `pdf_generator.py`: Generates the PDF market snapshot report using `reportlab`.
- `whatsapp_sender.py`: Uses Playwright to open WhatsApp Web, upload the PDF, and send it to the recipient.
- `requirements.txt`: Lists the Python dependencies required to run the project.
- `.gitignore`: Excludes local session files, cache files, and sensitive environment files from GitHub.
- `market_snapshot.pdf`: A sample generated PDF report.

---

## 4. Definition of “Top 10 Markets”

In this prototype, the “top 10 world markets” are represented by 10 major global stock market indices across North America, Europe, and Asia.

The selected indices are:

| Rank | Market | Region | Representative Index | Ticker |
|---|---|---|---|---|
| 1 | United States | North America | S&P 500 | `^GSPC` |
| 2 | United States | North America | Nasdaq Composite | `^IXIC` |
| 3 | Japan | Asia | Nikkei 225 | `^N225` |
| 4 | United Kingdom | Europe | FTSE 100 | `^FTSE` |
| 5 | Germany | Europe | DAX | `^GDAXI` |
| 6 | France | Europe | CAC 40 | `^FCHI` |
| 7 | Hong Kong | Asia | Hang Seng Index | `^HSI` |
| 8 | China | Asia | SSE Composite | `000001.SS` |
| 9 | India | Asia | NIFTY 50 | `^NSEI` |
| 10 | Canada | North America | S&P/TSX Composite | `^GSPTSE` |

This definition uses representative major indices rather than ranking exchanges strictly by market capitalization. The purpose is to create a practical market snapshot across major global regions.

---

## 5. Data Source

The project attempts to retrieve recent market data using the Python package `yfinance`, which accesses market data associated with Yahoo Finance.

For each index, the program attempts to retrieve recent historical price data and calculate:

- latest market level;
- daily change;
- daily percentage change.

The daily change is calculated using the latest two available closing prices:

```text
Daily Change = Latest Close - Previous Close

Daily Change % = (Daily Change / Previous Close) × 100
```

### Live Data and Mock Fallback

During development, Yahoo Finance / `yfinance` may rate-limit automated requests. When this happens, the program falls back to clearly labelled mock data.

The generated PDF includes a `Data Status` column, which indicates whether each row uses:

- `Live data`, or
- `Mock fallback`.

The mock fallback is included only for local development and demonstration. It is not presented as live market data.

For a production version, the market data module could be replaced with a more stable official or paid financial market data API.

---

## 6. System Workflow

```text
Run main.py
   ↓
Retrieve live market data or use labelled mock fallback data
   ↓
Generate PDF market snapshot
   ↓
Ask user for WhatsApp recipient phone number or chat/contact name
   ↓
Open WhatsApp Web using Playwright
   ↓
Upload generated PDF
   ↓
Send PDF to recipient
```

---

## 7. Local Setup Instructions

### 7.1 Create and Activate Environment

This project was developed using Python 3.12.13 in a conda environment.

Example:

```bash
conda create -n internexercise python=3.12
conda activate internexercise
```

If using VS Code, make sure the selected Python interpreter points to the conda environment.

---

### 7.2 Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Then install Playwright browser components:

```bash
playwright install
```

Playwright requires this additional installation step because it downloads browser binaries used for browser automation.

---

### 7.3 Run the Program

Run:

```bash
python main.py
```

If the terminal does not point to the correct conda environment, run the script using the full Python path. For example:

```bash
D:\Tools\anaconda\envs\internexercise\python.exe main.py
```

---

## 8. How to Use

After running the program, it will:

1. fetch or prepare market data;
2. generate a PDF report in the `output/` folder;
3. ask for a WhatsApp recipient;
4. open WhatsApp Web;
5. upload and send the generated PDF.

Example recipient input:

```text
+852 9576 0607
```

or:

```text
Market Bot Test
```

The program accepts either:

- a phone number with country code; or
- a WhatsApp contact/group chat name.

For the first run, WhatsApp Web may ask the user to scan a QR code. After login, the browser session is saved locally in the `whatsapp_session/` folder.

---

## 9. Demo

A demo video is provided separately.

The demo shows:

1. running `main.py`;
2. generating the PDF report;
3. opening WhatsApp Web automatically;
4. uploading the generated PDF;
5. sending the PDF successfully through WhatsApp.

Demo video link:Demo video link: [Watch the demo video](https://drive.google.com/file/d/1lcUji3gOCy4F4SaY5SeaLbGqNlXUOP0F/view?usp=sharing)

---

## 10. Credentials and Security Notes

This prototype does not require API keys.

However, it uses WhatsApp Web browser automation. The local WhatsApp Web login session is stored in:

```text
whatsapp_session/
```

This folder should not be uploaded to GitHub because it may contain local browser session data.

The `.gitignore` file excludes:

```text
whatsapp_session/
__pycache__/
*.pyc
.env
```

---

## 11. Limitations

This project is a local prototype, not a production-ready WhatsApp bot.

Main limitations include:

1. **Yahoo Finance / yfinance rate limiting**  
   Live market data retrieval may fail if automated requests are temporarily rate-limited. The project includes clearly labelled mock fallback data for local development and demonstration.

2. **WhatsApp Web automation stability**  
   The WhatsApp sending function depends on WhatsApp Web’s user interface. If WhatsApp changes its HTML structure or button labels, the automation selectors may need to be updated.

3. **Manual WhatsApp Web login required**  
   The first run requires the user to scan the WhatsApp Web QR code manually.

4. **Local environment dependency**  
   The prototype runs on a local machine and requires a browser session. It is not deployed as a cloud service.

5. **Not a full webhook-based bot**  
   This version demonstrates WhatsApp delivery through WhatsApp Web automation. A production version should use the WhatsApp Business Cloud API and webhooks to receive WhatsApp commands and send responses automatically.

---

## 12. Production Improvement Plan

For production deployment, the system could be improved as follows:

1. Replace WhatsApp Web automation with the WhatsApp Business Cloud API.
2. Use webhook endpoints to receive incoming WhatsApp messages.
3. Trigger PDF generation when the user sends a command such as:

```text
market snapshot
```

4. Send the generated PDF back to the same WhatsApp chat using the official API.
5. Replace `yfinance` with a more stable official or paid financial data provider.
6. Add logging, error monitoring, and retry logic.
7. Deploy the service to a cloud platform.

A production workflow would look like this:

```text
User sends "market snapshot" on WhatsApp
   ↓
WhatsApp Business API webhook receives message
   ↓
Backend validates the command
   ↓
Market data module retrieves latest data
   ↓
PDF generator creates report
   ↓
WhatsApp API sends PDF back to user
```

---

## 13. Compliance Notes

This project is intended for demonstration purposes.

- Mock fallback data is clearly labelled and is not presented as live market data.
- No confidential API keys are included.
- WhatsApp session files are excluded from GitHub.
- The generated report is not intended as financial advice.
- Market data availability and freshness depend on the third-party data source.
- The WhatsApp Web automation approach is used for local demonstration; an official API-based approach is recommended for production.

---

## 14. Candidate

Candidate Name: YE, Ying Yui Helen
