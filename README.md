\# Automated NTP Configuration Using Python and Netmiko (ITT633)



Agentless network automation workflow to deploy, synchronize, and audit Network Time Protocol (NTP) configurations across Cisco IOS routers (`R1`–`R3`) in a GNS3 Out-of-Band (OOB) management topology (`192.168.100.0/24`).



\## Project Structure

\- `configure\_ntp.py` — Main Netmiko automation script for NTP deployment, `try/except` fault isolation, and CSV compliance auditing.

\- `ntp\_audit\_report.csv` — Automated post-deployment synchronization and stratum compliance report.

\- `automation.log` — Timestamped execution and error handling logs (`\[INFO]` / `\[ERROR]`).

\- `requirements.txt` — Python dependencies (`netmiko==4.8.0`).



\## Usage

1\. Install dependencies:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

