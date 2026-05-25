# Sysmon Setup

## Goal

Install Sysmon on the Windows endpoint to collect detailed process, command-line, network, and file event telemetry.

## System Details

| Field | Value |
| --- | --- |
| Hostname | `windows-endpoint` |
| Sysmon version | `TBD` |
| Config used | `TBD` |

## Install Sysmon

Download Sysmon from Microsoft Sysinternals and use a known defensive configuration such as SwiftOnSecurity's Sysmon config or Olaf Hartong's sysmon-modular configuration.

## Simple Version For This Lab

For version 1, install Sysmon first with its default configuration. Later, you can improve it with a stronger community config.

### 1. Download Sysmon

On the Windows endpoint, download Sysmon from Microsoft Sysinternals:

```text
https://learn.microsoft.com/sysinternals/downloads/sysmon
```

Extract the ZIP file.

### 2. Open PowerShell As Administrator

Open:

```text
Start menu > PowerShell > Run as administrator
```

Change into the Sysmon folder. Example:

```powershell
cd "$env:USERPROFILE\Downloads\Sysmon"
```

### 3. Install Sysmon

Default install:

```powershell
.\Sysmon64.exe -accepteula -i
```

If you have a config file later:

```powershell
.\Sysmon64.exe -accepteula -i sysmonconfig.xml
```

## Validate Sysmon

```powershell
Get-Service Sysmon64
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 5
```

Expected:

```text
Sysmon64 service is running.
Recent Sysmon events are returned.
```

## Generate A Test Event

Run:

```powershell
whoami
powershell.exe -NoProfile -ExecutionPolicy Bypass
```

Then check:

```powershell
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 10
```

## Important Event IDs

| Event ID | Meaning | Use In This Project |
| --- | --- | --- |
| 1 | Process creation | Detect PowerShell and discovery commands |
| 3 | Network connection | Investigate outbound connections |
| 7 | Image loaded | Optional deeper investigation |
| 11 | File created | Optional suspicious file activity |
| 22 | DNS query | Optional network investigation |

## Wazuh Validation

- [ ] Sysmon event channel is being collected.
- [ ] Process creation events appear in Wazuh.
- [ ] PowerShell command line evidence appears in alerts.

In Wazuh, search for:

```text
sysmon
powershell.exe
whoami
```

## Troubleshooting: No PowerShell Events In Wazuh

If Sysmon works locally but Wazuh does not show `powershell.exe`, verify the Windows event channel is being collected.

### 1. Confirm Sysmon Works Locally

On the Windows endpoint, run PowerShell as Administrator:

```powershell
Get-Service Sysmon64
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 5
```

Generate a fresh event:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass
whoami
```

Search locally:

```powershell
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 20 |
  Where-Object { $_.Message -match "powershell.exe|whoami|ExecutionPolicy" } |
  Select-Object TimeCreated, Id, ProviderName, Message
```

If this returns events, Sysmon is working.

### 2. Add Sysmon Event Channel To Wazuh Agent

On the Windows endpoint, open Notepad as Administrator and edit:

```text
C:\Program Files (x86)\ossec-agent\ossec.conf
```

If that file does not exist, locate the Wazuh agent config:

```powershell
Get-Service WazuhSvc | Select-Object Name, Status, PathName
Get-ChildItem "C:\Program Files*" -Recurse -Filter ossec.conf -ErrorAction SilentlyContinue
Get-ChildItem "C:\Program Files*" -Recurse -Filter ossec-agent.conf -ErrorAction SilentlyContinue
```

Common locations include:

```text
C:\Program Files (x86)\ossec-agent\ossec.conf
C:\Program Files\ossec-agent\ossec.conf
C:\Program Files (x86)\ossec-agent\ossec-agent.conf
```

Open the file that exists as Administrator.

Inside `<ossec_config>`, add:

```xml
  <localfile>
    <location>Microsoft-Windows-Sysmon/Operational</location>
    <log_format>eventchannel</log_format>
  </localfile>
```

Save the file.

Restart the Wazuh agent in PowerShell as Administrator:

```powershell
Restart-Service WazuhSvc
Get-Service WazuhSvc
```

### 3. Search Again In Wazuh

In Wazuh:

```text
Threat Hunting > Events
Agent: windows-endpoint
Time range: Last 1 hour
```

First remove the search text completely and click `Refresh`.

Then search:

```text
sysmon
powershell.exe
ExecutionPolicy
whoami
```

### 4. Check Wazuh Agent Logs

On the Windows endpoint, open PowerShell as Administrator:

```powershell
Get-Content "C:\Program Files (x86)\ossec-agent\ossec.log" -Tail 80
```

Look for errors reading the Sysmon event channel.

## Evidence

```markdown
![Sysmon alert evidence](../screenshots/powershell-alert.png)
```
