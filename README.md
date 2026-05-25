# SOC Home Lab: SIEM-Based Threat Detection and Incident Response

## Overview

This project simulates a small Security Operations Centre environment using Wazuh, Ubuntu Linux, Windows, Sysmon, Nmap, PowerShell, and controlled attack simulations. The lab collects endpoint logs, detects suspicious activity, maps alerts to MITRE ATT&CK, and documents investigations through incident reports.

The goal is to build a mini company network, generate safe attacker-like activity inside the lab, detect it in a SIEM, investigate the evidence, and write professional incident reports.

## Start Here

Use `START-HERE.md` as the step-by-step workflow for building and documenting the lab.

## Objectives

- Deploy a SIEM using Wazuh.
- Collect Linux and Windows endpoint logs.
- Install and configure Sysmon on Windows.
- Simulate common attacker behaviours in a local lab.
- Detect SSH brute-force attempts, port scanning, suspicious PowerShell, and account discovery.
- Investigate alerts using Wazuh evidence.
- Write incident reports with containment and remediation steps.

## Tools Used

- Wazuh
- Ubuntu Server
- Ubuntu endpoint
- Windows 10/11 endpoint
- Sysmon
- Nmap
- PowerShell
- MITRE ATT&CK
- Python
- Markdown
- VS Code
- Git/GitHub

## Lab Architecture

Minimum lab:

| System | Purpose | Example IP |
| --- | --- | --- |
| Wazuh server | Central SIEM/XDR manager and dashboard | `192.168.56.10` |
| Ubuntu endpoint | Linux victim endpoint | `192.168.56.20` |
| Windows endpoint | Windows victim endpoint with Sysmon | `192.168.56.30` |
| Attacker VM | Safe local attack simulation host | `192.168.56.40` |

Update the IP addresses above to match your actual lab.

## Detection Scenarios

| Scenario | Data Source | Expected Detection | MITRE ATT&CK |
| --- | --- | --- | --- |
| SSH brute force | Linux `/var/log/auth.log` | Multiple failed SSH logins from one source IP | T1110 - Brute Force |
| Port scan | Network/service logs and Wazuh alerts | One source probing many ports | T1046 - Network Service Discovery |
| Suspicious PowerShell | Windows Sysmon/Event logs | PowerShell with suspicious flags | T1059.001 - PowerShell |
| Account discovery | Windows Sysmon and Linux auth/process evidence | User/group discovery commands | T1087 - Account Discovery |
| New account creation | Linux auth logs and Windows Security logs | New local user created | T1136 - Create Account |

## Project Structure

```text
soc-home-lab/
|-- README.md
|-- architecture/
|   |-- lab-diagram.md
|   `-- network-design.md
|-- setup-guides/
|   |-- 01-wazuh-server-setup.md
|   |-- 02-linux-agent-setup.md
|   |-- 03-windows-agent-setup.md
|   `-- 04-sysmon-setup.md
|-- detection-rules/
|   |-- ssh-bruteforce-rule.md
|   |-- port-scan-rule.md
|   |-- suspicious-powershell-rule.md
|   `-- account-discovery-rule.md
|-- attack-simulation/
|   |-- ssh-bruteforce.md
|   |-- port-scan.md
|   |-- suspicious-powershell.md
|   `-- account-discovery.md
|-- incident-reports/
|   |-- incident-001-ssh-bruteforce.md
|   |-- incident-002-port-scan.md
|   |-- incident-003-suspicious-powershell.md
|   `-- incident-004-account-discovery.md
|-- screenshots/
|-- scripts/
|   `-- analyze_alerts.py
`-- references.md
```

## Current Checklist

- [ ] Wazuh server deployed
- [ ] Linux endpoint connected
- [ ] Windows endpoint connected
- [ ] Sysmon installed
- [ ] Linux auth logs collected
- [ ] Windows Sysmon logs collected
- [ ] SSH brute-force simulated
- [ ] Port scan simulated
- [ ] Suspicious PowerShell simulated
- [ ] Alerts captured in Wazuh
- [ ] Screenshots saved
- [ ] Detection rules documented
- [ ] MITRE ATT&CK mappings added
- [ ] Incident reports written
- [ ] Optional Python alert analyzer added
- [ ] Project pushed to GitHub

## Evidence To Collect

Add screenshots to `screenshots/` as the lab is built:

- `wazuh-dashboard.png`
- `connected-agents.png`
- `ssh-bruteforce-alert.png`
- `port-scan-alert.png`
- `powershell-alert.png`
- `account-discovery-alert.png`

## Optional Alert Analyzer

The script at `scripts/analyze_alerts.py` summarizes exported Wazuh alerts from JSON, JSONL, or CSV.

Example:

```bash
python scripts/analyze_alerts.py exports/wazuh-alerts.json
```

## Skills Demonstrated

- SIEM deployment and monitoring
- Endpoint log collection
- Linux security monitoring
- Windows event logging
- Sysmon telemetry analysis
- Detection engineering
- Incident response documentation
- MITRE ATT&CK mapping
- Python security automation
