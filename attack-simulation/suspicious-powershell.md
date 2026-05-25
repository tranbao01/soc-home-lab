# Attack Simulation: Suspicious PowerShell

## Purpose

Run suspicious but non-destructive PowerShell commands on the Windows endpoint to validate Sysmon and Wazuh detection.

## Scope

Run only inside your Windows lab VM.

| Field | Value |
| --- | --- |
| Endpoint | `windows-endpoint` |
| User | `TBD` |
| Data source | Sysmon Event ID 1 |

## Commands

Open PowerShell and run:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass
whoami
net user
net localgroup administrators
```

Optional encoded command test using a harmless command:

```powershell
$command = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes("whoami"))
powershell.exe -EncodedCommand $command
```

## Expected Result

Wazuh should show PowerShell process creation evidence and suspicious command-line flags.

## Evidence To Capture

- Screenshot of Wazuh alert: `screenshots/powershell-alert.png`
- Hostname
- Username
- Process name
- Full command line
- Parent process
- Timestamp

## Investigation Questions

- Which user ran PowerShell?
- Was the command launched interactively?
- Was `-ExecutionPolicy Bypass`, `-NoProfile`, or `-EncodedCommand` present?
- Did account discovery happen immediately after PowerShell execution?

