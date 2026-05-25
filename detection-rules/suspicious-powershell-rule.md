# Detection Rule: Suspicious PowerShell

## Objective

Detect PowerShell execution with flags commonly used during attacker activity.

## Data Source

- Windows Sysmon Event ID 1 - Process creation
- Windows PowerShell logs where enabled
- Wazuh Windows agent

## Detection Logic

Trigger when `powershell.exe` or `pwsh.exe` runs with suspicious command-line arguments.

Example logic:

```text
IF process.name IN ("powershell.exe", "pwsh.exe")
AND command_line contains one of:
  "-ExecutionPolicy Bypass"
  "-NoProfile"
  "-EncodedCommand"
  "-WindowStyle Hidden"
THEN alert as suspicious PowerShell execution
```

## Evidence Fields

| Field | Description |
| --- | --- |
| `timestamp` | Time of process execution |
| `agent.name` | Windows endpoint |
| `win.eventdata.user` | User context |
| `win.eventdata.image` | Process path |
| `win.eventdata.commandLine` | Full command line |
| `win.eventdata.parentImage` | Parent process |
| `win.eventdata.processId` | Process ID |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Execution | T1059.001 - PowerShell |
| Defense Evasion | T1562.001 - Impair Defenses, if policy bypass is used |

## Expected Alert

```text
Suspicious PowerShell execution detected on <windows-host>.
```

## Tuning Notes

- Administrators may use some flags legitimately.
- Review parent process and user context before escalating.
- Treat encoded commands and hidden windows as higher risk.

## Test Procedure

Use `attack-simulation/suspicious-powershell.md`.

