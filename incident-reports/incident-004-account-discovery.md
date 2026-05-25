# Incident 004: Account Discovery Activity

## Summary

Account discovery commands were executed on the Windows endpoint and detected through Sysmon process creation telemetry collected by Wazuh.

## Incident Details

| Field | Value |
| --- | --- |
| Date/time | `2026-05-24 16:37:00 Australia/Sydney` |
| Severity | `Low - Wazuh rule level 3` |
| Affected host | `windows-endpoint` |
| Username | `NT AUTHORITY\SYSTEM` |
| Detection source | Sysmon Event ID 1, Wazuh Windows agent |
| Alert name | `Discovery activity executed` |
| Alert rule ID | `92031` |
| MITRE technique | `T1087 - Account Discovery` |

## Evidence

```markdown
![Account discovery alert](../screenshots/account-discovery-alert.png)
```

Commands observed:

```text
net user
```

Key event fields:

```text
agent.name: windows-endpoint
data.win.system.channel: Microsoft-Windows-Sysmon/Operational
data.win.system.eventID: 1
data.win.eventdata.image: C:\Windows\SysWOW64\net1.exe
data.win.eventdata.commandLine: C:\Windows\system32\net1 user
data.win.eventdata.parentImage: C:\Windows\SysWOW64\net.exe
data.win.eventdata.parentCommandLine: net user
data.win.eventdata.user: NT AUTHORITY\SYSTEM
rule.id: 92031
rule.description: Discovery activity executed
rule.mitre.id: T1087
```

## Timeline

| Time | Event |
| --- | --- |
| `16:37:10` | Sysmon recorded process creation for `net1.exe` with command line `net1 user` |
| `16:37:10` | Parent process recorded as `net.exe` with parent command line `net user` |
| `16:37:00` | Wazuh generated rule `92031`: `Discovery activity executed` |
| `16:37:00` | Analyst reviewed Sysmon event fields, user context, parent process, and MITRE mapping |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Discovery | T1087 - Account Discovery |

## Impact

No compromise occurred in this lab simulation. In a real environment, account discovery can indicate an attacker is learning the environment before privilege escalation or lateral movement.

## Containment

- Confirm whether the commands were expected administrative activity.
- Review the user session and parent process.
- Correlate with suspicious PowerShell, login failures, or new account creation.

## Remediation

- Monitor account discovery commands.
- Limit unnecessary local administrator access.
- Review privileged group membership.
- Use least privilege for normal user accounts.

## Lessons Learned

- Discovery commands are often low severity alone but important in sequence.
- Parent process and user context help separate admin activity from suspicious behavior.
- Account discovery should be correlated with later persistence or lateral movement attempts.
- Sysmon Event ID 1 provides valuable command-line, parent process, user, and hash evidence for Windows discovery activity.
