# Detection Rule: SSH Brute Force

## Objective

Detect repeated failed SSH login attempts against the Linux endpoint from the same source IP address.

## Data Source

- Linux `/var/log/auth.log`
- Wazuh Linux agent
- SSH authentication logs

## Detection Logic

Trigger when one source IP generates multiple failed SSH authentication attempts against the same host in a short time window.

Example logic:

```text
IF event contains "Failed password"
AND source.ip is the same
AND count >= 5
AND timeframe <= 5 minutes
THEN alert as possible SSH brute force
```

## Evidence Fields

| Field | Description |
| --- | --- |
| `timestamp` | Time of failed login |
| `agent.name` | Target endpoint |
| `srcip` / `source.ip` | Source IP address |
| `user` | Attempted username |
| `rule.id` | Wazuh rule ID |
| `rule.description` | Alert description |
| `rule.level` | Severity |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Credential Access | T1110 - Brute Force |

## Expected Alert

```text
Possible SSH brute force attempt from <attacker-ip> against <linux-endpoint>.
```

## Tuning Notes

- Increase the threshold if normal failed logins are common.
- Add known admin jump boxes to an allowlist if needed.
- Correlate with successful SSH login after multiple failures.

## Test Procedure

Use `attack-simulation/ssh-bruteforce.md`.

