# Incident 002: Port Scan Detected

## Summary

Network service discovery activity was simulated with Nmap against the Ubuntu endpoint.

## Incident Details

| Field | Value |
| --- | --- |
| Date/time | `2026-05-24 16:09 Australia/Sydney` |
| Severity | `Medium` |
| Affected host | `ubuntu-endpoint` |
| Source IP | `192.168.56.1` if Windows host ran Nmap |
| Target IP | `192.168.56.102` |
| Detection source | Nmap output and Wazuh service log evidence |
| Alert name | `sshd: connection reset / connection reset by peer` |
| Alert rule ID | `5762`, `5740` |

## Evidence

```markdown
![Port scan alert](../screenshots/port-scan-alert.png)
```

Nmap output:

```text
Starting Nmap 7.99 ( https://nmap.org ) at 2026-05-24 16:09 +1000
Nmap scan report for 192.168.56.102
Host is up (0.0054s latency).
Not shown: 999 filtered tcp ports (no-response)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 10.2p1 Ubuntu 2ubuntu3.2 (Ubuntu Linux; protocol 2.0)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 7.67 seconds
```

Wazuh evidence observed:

```text
sshd: connection reset
sshd: connection reset by peer
```

These events occurred on `ubuntu-endpoint` shortly after the Nmap scan. Nmap did not appear by name in Wazuh because endpoint logs usually record the network/service behavior caused by the scan, not the scanner tool name.

## Timeline

| Time | Event |
| --- | --- |
| `16:09:00` | Nmap service/version scan started against `192.168.56.102` |
| `16:09:00` | Nmap reported host up with `0.0054s` latency |
| `16:09:00` | Nmap identified `22/tcp` open running OpenSSH on Ubuntu Linux |
| `16:09:00` | Nmap reported `999` filtered TCP ports with no response |
| `15:58:09` | Wazuh recorded SSH connection reset events on `ubuntu-endpoint` |
| `16:09:08` | Nmap scan completed after `7.67` seconds |
| `16:09:08` | Analyst reviewed open services and Wazuh evidence |

## MITRE ATT&CK Mapping

| Tactic | Technique |
| --- | --- |
| Discovery | T1046 - Network Service Discovery |

## Impact

No compromise occurred in this lab simulation. In a real environment, port scanning may be a precursor to exploitation because it identifies exposed services and versions.

## Containment

- Confirm whether the source IP is authorized.
- Block unauthorized scanning sources.
- Review firewall and endpoint logs for follow-up activity.

## Remediation

- Close unnecessary services.
- Restrict management ports to trusted sources.
- Keep exposed services patched.
- Monitor for scanning followed by login attempts or exploitation.

## Lessons Learned

- Port scan evidence helps identify exposed attack surface.
- Reconnaissance alerts are more valuable when correlated with later activity.
- Service/version data from scans helps prioritize remediation.
- Nmap may not appear by tool name in endpoint logs; analysts should look for scan-caused service or firewall events.
