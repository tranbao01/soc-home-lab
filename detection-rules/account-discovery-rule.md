# Detection Rule: Account Discovery

## Objective

Detect commands used to discover local users, groups, and privileges.

## Data Source

- Windows Sysmon Event ID 1 - Process creation
- Linux auth/process logs where available
- Wazuh endpoint telemetry

## Detection Logic

Trigger when common account or privilege discovery commands are executed.

Example Windows logic:

```text
IF process.name IN ("whoami.exe", "net.exe", "net1.exe")
AND command_line contains one of:
  "whoami"
  "net user"
  "net localgroup"
  "net localgroup administrators"
THEN alert as possible account discovery
```

Example Linux logic:

```text
IF command contains one of:
  "id"
  "whoami"
  "sudo -l"
  "cat /etc/passwd"
THEN alert as possible account discovery
```

## Evidence Fields

| Field | Description |
| --- | --- |
| `timestamp` | Time of command |
| `agent.name` | Endpoint |
| `user.name` | User context |
| `process.name` | Executed process |
| `process.command_line` | Full command line |
| `process.parent.name` | Parent process |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Discovery | T1087 - Account Discovery |
| Discovery | T1069 - Permission Groups Discovery |

## Expected Alert

```text
Possible account or group discovery command executed on <host>.
```

## Tuning Notes

- These commands are common during administration.
- Correlate with suspicious parent processes, unusual users, or recent authentication failures.
- Lower severity may be appropriate unless combined with other suspicious events.

## Test Procedure

Use `attack-simulation/account-discovery.md`.

