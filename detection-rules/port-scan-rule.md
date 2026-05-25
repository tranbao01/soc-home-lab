# Detection Rule: Port Scan

## Objective

Detect reconnaissance activity where one source IP probes multiple ports on one endpoint.

## Data Source

- Wazuh alerts
- Network connection logs where available
- Linux endpoint service and firewall logs if configured
- Nmap scan evidence from attacker VM

## Detection Logic

Trigger when one source IP connects to or probes many destination ports on the same host within a short time window.

Example logic:

```text
IF source.ip is the same
AND destination.ip is the same
AND distinct(destination.port) >= 10
AND timeframe <= 5 minutes
THEN alert as possible port scan
```

## Evidence Fields

| Field | Description |
| --- | --- |
| `timestamp` | Time of scan activity |
| `source.ip` | Scanning host |
| `destination.ip` | Target host |
| `destination.port` | Ports contacted |
| `service.name` | Detected service if available |
| `agent.name` | Endpoint reporting the activity |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Discovery | T1046 - Network Service Discovery |

## Expected Alert

```text
Possible network service discovery or port scan from <attacker-ip> against <target-ip>.
```

## Practical Lab Note

In this lab, Wazuh may not label the activity as `nmap`. A basic Nmap scan can appear as service-level evidence such as:

```text
sshd: connection reset
sshd: connection reset by peer
```

For stronger detection, collect firewall logs such as `/var/log/ufw.log` and look for repeated blocked or rejected connections from the same source IP across many destination ports.

## Tuning Notes

- Vulnerability scanners and monitoring tools can cause similar activity.
- Document known benign scanners to reduce false positives.
- Combine port count, time window, and source reputation for better accuracy.

## Test Procedure

Use `attack-simulation/port-scan.md`.
