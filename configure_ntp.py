import csv
import logging
from datetime import datetime
from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

routers = ["192.168.100.1", "192.168.100.2", "192.168.100.3"]
username = "admin"
password = "cisco"

ntp_commands = [
    "ntp server 192.168.100.254",
    "service timestamps log datetime msec"
]

audit_rows = []

for ip in routers:
    device = {
        "device_type": "cisco_ios",
        "host": ip,
        "username": username,
        "password": password,
        "secret": password,
        "timeout": 10,
    }

    try:
        print(f"[*] Connecting to {ip}...")
        logging.info(f"Connecting to {ip}")
        conn = ConnectHandler(**device)
        conn.enable()

        conn.send_config_set(ntp_commands)
        conn.save_config()
        print(f"[+] NTP configured & saved on {ip}")
        logging.info(f"NTP configured and saved to NVRAM on {ip}")

        ntp_out = conn.send_command("show ntp status")
        sync_status = "Synchronized" if "Clock is synchronized" in ntp_out else "Unsynchronized"
        stratum = "3" if "stratum 3" in ntp_out else "N/A"
        peer = "192.168.100.254" if "192.168.100.254" in ntp_out else "None"
        compliance = "No Drift (Compliant)" if sync_status == "Synchronized" else "Drift Detected"

        audit_rows.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ip,
            sync_status,
            stratum,
            peer,
            compliance
        ])
        conn.disconnect()

    except (NetmikoTimeoutException, NetmikoAuthenticationException, Exception) as e:
        print(f"[!] ERROR connecting to {ip}: {e}")
        logging.error(f"Failed to configure {ip}: {e}")
        audit_rows.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ip,
            "Unreachable",
            "N/A",
            "None",
            "Non-Compliant (Offline)"
        ])

with open("ntp_audit_report.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Timestamp", "Device_IP", "Sync_Status", "Stratum", "Active_Peer", "Compliance_Status"])
    writer.writerows(audit_rows)

print("[*] Audit report saved to ntp_audit_report.csv")
logging.info("Audit report generated: ntp_audit_report.csv")