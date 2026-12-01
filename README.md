# Nmap Security Dashboard

A small Python and FastAPI dashboard that displays Nmap results in a browser. Live scans run on your own computer. The [public download page](https://nmap-security-dashboard-1.onrender.com/) links to the project ZIP and setup instructions.

## Saved demo

The local dashboard opens with [saved sample results](scan_results_scanme_nmap_org.json) so you can see the table before starting a scan. The sample is a recording from an earlier run and does not represent current network conditions.

<img width="1027" height="610" alt="Earlier version of the Nmap Security Dashboard" src="https://github.com/user-attachments/assets/37996799-6c3f-4207-af3d-de5f49e089a9" />

## Run locally

Use [Python](https://www.python.org/downloads/) 3.11 or 3.12. Install [Nmap](https://nmap.org/download.html) and add it to your PATH if you plan to run live scans.

1. [Download the project ZIP](https://github.com/samrudhi-builds/nmap-security-dashboard/archive/refs/heads/main.zip), extract it, and open a terminal in the extracted folder.
2. Create a virtual environment with `python -m venv .venv` and activate it.
   - macOS or Linux: `source .venv/bin/activate`
   - Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
3. Run `python -m pip install -r requirements.txt`.
4. Run `python main.py` and open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

The local server listens only on your computer. The dashboard shows the saved results on startup. Starting a live scan requires a hostname or IP address and an explicit click on **Scan target**.

## Authorized use

This project is for education and authorized security testing. Use it at your own risk. Only scan systems you own or have explicit permission to test. See the [MIT License](LICENSE) for warranty and liability terms.
