# Incident 003: Suspicious PowerShell Execution

## Summary

PowerShell was executed with suspicious flags on the Windows endpoint and detected through Sysmon/Wazuh telemetry.

## Incident Details

| Field | Value |
| --- | --- |
| Date/time | `2026-05-24 16:41:18 Australia/Sydney` |
| Severity | `Medium - Wazuh rule level 4` |
| Affected host | `windows-endpoint` |
| Username | `WINDOWS-ENDPOIN\trang` |
| Detection source | Sysmon Event ID 1, Wazuh Windows agent |
| Alert name | `Powershell process spawned powershell instance` |
| Alert rule ID | `92027` |
| MITRE technique | `T1059.001 - PowerShell` |

## Evidence

```markdown
![Suspicious PowerShell alert](../screenshots/powershell-alert.png)
```

Command line:

```text
"C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass
```

Parent process:

```text
C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
Parent command line: "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass
Parent user: WINDOWS-ENDPOIN\trang
```

Key event fields:

```text
agent.name: windows-endpoint
data.win.system.channel: Microsoft-Windows-Sysmon/Operational
data.win.system.eventID: 1
data.win.eventdata.image: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
data.win.eventdata.commandLine: "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass
data.win.eventdata.integrityLevel: High
data.win.eventdata.user: WINDOWS-ENDPOIN\trang
data.win.eventdata.parentImage: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
data.win.eventdata.hashes: SHA256=64DD55E1C2373DEED25C2776F553C632E58C45E56A0E4639DFD54EE97EAB9C19
rule.id: 92027
rule.description: Powershell process spawned powershell instance
rule.mitre.id: T1059.001
```

## Timeline

| Time | Event |
| --- | --- |
| `16:41:28` | Sysmon recorded process creation for `powershell.exe` |
| `16:41:28` | Command line included `-NoProfile` and `-ExecutionPolicy Bypass` |
| `16:41:18` | Wazuh generated rule `92027`: `Powershell process spawned powershell instance` |
| `16:41:18` | Analyst reviewed command line, parent process, user context, and MITRE mapping |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Execution | T1059.001 - PowerShell |
| Defense Evasion | T1562.001 - Impair Defenses, if policy bypass is used |

## Impact

No malicious payload was executed in this lab simulation. In a real environment, suspicious PowerShell may indicate script execution, defense evasion, download activity, or post-exploitation automation.

## Containment

- Identify the user and parent process.
- Review nearby process, network, and file events.
- Isolate the endpoint if command activity appears malicious.

## Remediation

- Enable PowerShell logging.
- Apply script block logging and module logging.
- Restrict PowerShell where appropriate.
- Review execution policy and application control options.
- Train analysts to inspect command-line evidence and parent process context.

## Lessons Learned

- Sysmon Event ID 1 gives useful command-line visibility.
- Suspicious flags are stronger when combined with parent process and user context.
- Encoded commands should be treated as higher priority.
- `-ExecutionPolicy Bypass` and `-NoProfile` are useful detection terms for suspicious PowerShell execution, especially when combined with parent process and user context.
