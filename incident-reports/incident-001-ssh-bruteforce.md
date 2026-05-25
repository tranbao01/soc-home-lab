# Incident 001: SSH Brute-Force Attempt

## Summary

Multiple failed SSH login attempts were detected against the Ubuntu endpoint. Wazuh generated SSH authentication alerts, including a brute-force alert for attempts against non-existent users.

## Incident Details

| Field | Value |
| --- | --- |
| Date/time | `2026-05-23 15:48:11 Australia/Sydney` |
| Severity | `High - Wazuh rule level 10` |
| Affected host | `ubuntu-endpoint` |
| Source IP | `192.168.56.1` |
| Target IP | `192.168.56.102` |
| Detection source | Wazuh Linux agent, `/var/log/auth.log` |
| Alert name | `sshd: brute force trying to get access to the system. Non existent user.` |
| Alert rule ID | `5712` |
| Related rule IDs | `5710`, `5503`, `2502` |
| Attempted username | `fakeuser` |

## Evidence

```markdown
![SSH brute-force alert](../screenshots/ssh-bruteforce-alert.png)
```

Key evidence:

- Wazuh displayed multiple SSH authentication events for `ubuntu-endpoint`.
- Highest-severity alert observed: rule ID `5712`, level `10`.
- Brute-force description observed: `sshd: brute force trying to get access to the system. Non existent user.`
- Supporting events included:
- Rule `5710`: `sshd: Attempt to login using a non-existent user`
  - Rule `5503`: `PAM: User login failed.`
  - Rule `2502`: `syslog: User missed the password more than one time`
- Events occurred around `2026-05-23 15:48:11`.
- Expanded event fields showed `data.srcip` as `192.168.56.1`.
- Expanded event fields showed `data.srcuser` as `fakeuser`.
- Raw log evidence showed an SSH failed password event for invalid user `fakeuser` from `192.168.56.1`.

## Timeline

| Time | Event |
| --- | --- |
| `15:42:49` | Raw SSH log recorded a failed password attempt for invalid user `fakeuser` from `192.168.56.1` |
| `15:48:11` | Failed SSH login attempts observed against `ubuntu-endpoint` |
| `15:48:11` | Wazuh generated multiple non-existent-user login alerts |
| `15:48:11` | Wazuh generated brute-force alert `5712` with level `10` |
| `15:48:11` | Analyst reviewed Wazuh Threat Hunting evidence and expanded event details |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Credential Access | T1110 - Brute Force |

## Impact

No confirmed unauthorized access occurred in this lab simulation. The activity indicates repeated SSH authentication failures and attempted access using non-existent users. In a real environment, this may indicate password guessing, credential stuffing, or reconnaissance before compromise.

## Containment

- Block or rate-limit the source IP if malicious.
- Confirm whether any successful login followed the failed attempts.
- Review authentication logs for other targeted accounts.

## Remediation

- Enforce strong passwords or SSH keys.
- Disable direct root SSH login.
- Enable multi-factor authentication where possible.
- Configure account lockout or rate limiting.
- Restrict SSH access to trusted networks.

## Lessons Learned

- Wazuh can detect repeated failed SSH authentication attempts.
- Source IP, username, and timeline are critical for triage.
- Brute-force alerts should be correlated with successful logins.
- Expanding the event details in Wazuh was necessary to capture `data.srcip`, `data.srcuser`, and raw log evidence.
