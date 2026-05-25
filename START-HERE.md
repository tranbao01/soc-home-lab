# Start Here: How To Use This Project

This project is your working folder for building a SOC home lab. You will use it to plan the lab, record setup steps, save screenshots, document detections, and write incident reports.

Think of the repo as your portfolio evidence binder.

## Step 1: Open The Project

Open this folder in VS Code:

```text
C:\Users\trang\Projects\Cybersecurity Projects\soc-home-lab
```

Start with these files:

| File | Purpose |
| --- | --- |
| `START-HERE.md` | Main step-by-step workflow |
| `setup-guides/00-phase-1-build-checklist.md` | Build checklist |
| `architecture/network-design.md` | IP addresses, VM specs, and network plan |
| `project-log.md` | Running journal of decisions and progress |
| `README.md` | Final GitHub-facing project summary |

## Step 2: Choose Your VM Platform

Choose one:

```text
VirtualBox
VMware
Hyper-V
```

Recommended for this project: `VirtualBox`, unless you already use another platform.

After choosing, update:

```text
architecture/network-design.md
project-log.md
setup-guides/00-phase-1-build-checklist.md
```

## Step 3: Build The Lab Network

Create a private lab network.

Default design:

| Machine | Role | IP |
| --- | --- | --- |
| `wazuh-server` | SIEM server | `192.168.56.10` |
| `ubuntu-endpoint` | Linux victim endpoint | `192.168.56.20` |
| `windows-endpoint` | Windows victim endpoint | `192.168.56.30` |
| `attacker-vm` | Attack simulation VM | `192.168.56.40` |

Use `architecture/network-design.md` as your build sheet.

## Step 4: Install Wazuh Server

Follow:

```text
setup-guides/00a-create-ubuntu-server-vm-virtualbox.md
setup-guides/01-wazuh-server-setup.md
```

Your goal:

- Ubuntu Server VM created.
- Wazuh installed.
- Wazuh dashboard opens in the browser.
- Dashboard screenshot saved.

Save this screenshot as:

```text
screenshots/wazuh-dashboard.png
```

Then update:

```text
setup-guides/01-wazuh-server-setup.md
project-log.md
```

## Step 5: Connect The Linux Endpoint

Follow:

```text
setup-guides/00b-create-ubuntu-endpoint-vm-virtualbox.md
setup-guides/02-linux-agent-setup.md
```

Your goal:

- Ubuntu endpoint is created.
- SSH is enabled.
- Wazuh Linux agent is installed.
- Linux endpoint appears as active in Wazuh.

Update:

```text
architecture/network-design.md
setup-guides/02-linux-agent-setup.md
project-log.md
```

## Step 6: Connect The Windows Endpoint

Follow:

```text
setup-guides/00c-create-windows-endpoint-vm-virtualbox.md
setup-guides/03-windows-agent-setup.md
setup-guides/04-sysmon-setup.md
setup-guides/05-phase-1-validation.md
```

Your goal:

- Windows endpoint is created.
- Wazuh Windows agent is installed.
- Sysmon is installed.
- Windows endpoint appears as active in Wazuh.
- Sysmon events appear in Wazuh.

Save this screenshot as:

```text
screenshots/connected-agents.png
```

## Step 7: Run Safe Attack Simulations

Only run these inside your own lab network.

Use these files:

| Scenario | Guide |
| --- | --- |
| SSH brute force | `attack-simulation/ssh-bruteforce.md` |
| Port scan | `attack-simulation/port-scan.md` |
| Suspicious PowerShell | `attack-simulation/suspicious-powershell.md` |
| Account discovery | `attack-simulation/account-discovery.md` |

Run one scenario at a time. After each one:

- Check Wazuh for alerts.
- Save a screenshot.
- Record the alert rule ID, timestamp, source IP, target host, and evidence.
- Update `project-log.md`.

## Step 8: Document Detection Rules

Use these files to explain how each detection works:

```text
detection-rules/ssh-bruteforce-rule.md
detection-rules/port-scan-rule.md
detection-rules/suspicious-powershell-rule.md
detection-rules/account-discovery-rule.md
```

For each rule, fill in:

- Data source.
- Detection logic.
- Evidence fields.
- MITRE ATT&CK mapping.
- Tuning notes.
- Test result.

## Step 9: Write Incident Reports

Use these templates:

```text
incident-reports/incident-001-ssh-bruteforce.md
incident-reports/incident-002-port-scan.md
incident-reports/incident-003-suspicious-powershell.md
incident-reports/incident-004-account-discovery.md
```

Each report should include:

- Incident title.
- Date/time.
- Severity.
- Affected host.
- Source IP.
- Detection source.
- Evidence.
- Timeline.
- MITRE ATT&CK mapping.
- Impact.
- Containment.
- Remediation.
- Lessons learned.

## Step 10: Optional Alert Analysis With Python

If you export alerts from Wazuh as JSON, JSONL, NDJSON, or CSV, run:

```powershell
py -3 scripts/analyze_alerts.py exports/wazuh-alerts.json
```

The script summarizes:

- Top source IPs.
- Most common alert types.
- Most targeted users.
- Failed login related alerts.
- Alerts by severity.
- Alerts by agent.

## Step 11: Update The README

When the lab works, update:

```text
README.md
```

Make sure the README includes:

- What you built.
- Tools used.
- Network diagram.
- Detection scenarios.
- Screenshots.
- Incident report links.
- Skills demonstrated.

This is the main file people will see on GitHub.

## Step 12: Commit Your Work

Check what changed:

```powershell
git status
```

Stage files:

```powershell
git add .
```

Commit:

```powershell
git commit -m "Create SOC home lab project structure"
```

Later, after adding evidence:

```powershell
git commit -m "Document Wazuh server setup"
git commit -m "Add Linux and Windows endpoint evidence"
git commit -m "Add incident reports for detection scenarios"
```

## How You Should Work Day To Day

Use this loop:

1. Pick one checklist item.
2. Do the lab action.
3. Take a screenshot if there is evidence.
4. Update the matching setup guide or report.
5. Add a short note to `project-log.md`.
6. Commit the progress when the step is complete.

## Phase Completion Checklist

Phase 1 is done when:

- [ ] Wazuh dashboard opens.
- [ ] Linux endpoint is active in Wazuh.
- [ ] Windows endpoint is active in Wazuh.
- [ ] Sysmon logs are visible.
- [ ] Connected agents screenshot is saved.

Phase 2 is done when:

- [ ] SSH brute-force alert is captured.
- [ ] Port scan alert or evidence is captured.
- [ ] Suspicious PowerShell alert is captured.
- [ ] Account discovery alert or evidence is captured.

Phase 3 is done when:

- [ ] SSH brute-force incident report is complete.
- [ ] Port scan incident report is complete.
- [ ] Suspicious PowerShell incident report is complete.
- [ ] Account discovery incident report is complete.

Phase 4 is optional and done when:

- [ ] Wazuh alerts are exported.
- [ ] `scripts/analyze_alerts.py` runs successfully.
- [ ] Alert summary output is saved or documented.

## Your Immediate Next Step

Start with:

```text
setup-guides/00-phase-1-build-checklist.md
```

Choose your VM platform, then create the Wazuh server VM.
