# Phase 1 Validation

## Goal

Confirm the SOC lab foundation is working before running detection scenarios.

Phase 1 is complete when:

- Wazuh dashboard is reachable.
- Linux endpoint is active.
- Windows endpoint is active.
- Sysmon is installed and producing events.
- Screenshots are saved as evidence.

## 1. Confirm Wazuh Dashboard

From the Windows host browser, open:

```text
https://192.168.56.101
```

Expected:

```text
Wazuh dashboard login succeeds.
```

Save screenshot:

```text
screenshots/wazuh-dashboard.png
```

## 2. Confirm Linux Agent

On the Ubuntu endpoint:

```bash
sudo systemctl status wazuh-agent --no-pager
hostname
```

Expected:

```text
wazuh-agent = active/running
hostname = ubuntu-endpoint
```

In Wazuh:

```text
Agents > ubuntu-endpoint > Active
```

## 3. Confirm Windows Agent

On the Windows endpoint, open PowerShell as Administrator:

```powershell
Get-Service WazuhSvc
hostname
```

Expected:

```text
WazuhSvc = Running
hostname = windows-endpoint
```

In Wazuh:

```text
Agents > windows-endpoint > Active
```

Save screenshot:

```text
screenshots/connected-agents.png
```

## 4. Confirm Sysmon

On the Windows endpoint:

```powershell
Get-Service Sysmon64
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 5
```

Expected:

```text
Sysmon64 = Running
Recent Sysmon events are returned.
```

Generate safe test events:

```powershell
whoami
powershell.exe -NoProfile -ExecutionPolicy Bypass
```

In Wazuh, search for:

```text
sysmon
powershell.exe
whoami
```

## 5. Update Documentation

Update these files:

```text
architecture/network-design.md
setup-guides/00-phase-1-build-checklist.md
project-log.md
```

Record:

- Actual Linux endpoint IP.
- Actual Windows endpoint IP.
- Linux Wazuh agent ID.
- Windows Wazuh agent ID.
- Sysmon version.
- Screenshot filenames.

## 6. Take Snapshot

In VirtualBox, snapshot the working lab VMs:

```text
wazuh-server: agents-connected
ubuntu-endpoint: agent-installed
windows-endpoint: agent-and-sysmon-installed
```

## Next Phase

After validation, continue to:

```text
attack-simulation/ssh-bruteforce.md
```

Run only one detection scenario at a time.

