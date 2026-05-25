# Attack Simulation: Port Scan

## Purpose

Use Nmap to scan the Ubuntu endpoint and validate reconnaissance detection.

## Scope

Only scan lab systems that you own.

| Field | Value |
| --- | --- |
| Attacker VM | `192.168.56.1` if using Windows host, or `192.168.56.40` if using attacker VM |
| Target endpoint | `192.168.56.102` |
| Tool | Nmap |

## Commands

Basic service scan:

```bash
nmap -sV 192.168.56.102
```

Optional more visible scan:

```bash
nmap -sS -T4 -p 1-1000 192.168.56.102
```

## Expected Result

Wazuh may not show the word `nmap`. Nmap often appears indirectly through service logs caused by the scan.

For example, if Nmap probes SSH, Wazuh may show:

```text
sshd: connection reset
sshd: connection reset by peer
```

These events are scan evidence, especially when they appear immediately after the Nmap command.

If you want stronger port-scan evidence, enable firewall logging on the Ubuntu endpoint and scan again.

## How To Search In Wazuh

In Wazuh:

1. Open `Threat Hunting`.
2. Select `ubuntu-endpoint`.
3. Open the `Events` tab.
4. Set time range to `Last 1 hour`.
5. Search for:

```text
connection reset
sshd
192.168.56.1
```

If using an attacker VM, search for the attacker VM IP instead of `192.168.56.1`.

## Optional: Enable UFW Firewall Logging For Stronger Evidence

On `ubuntu-endpoint`, allow SSH before enabling UFW:

```bash
sudo ufw allow 22/tcp
sudo ufw logging on
sudo ufw enable
sudo ufw status verbose
```

Confirm `/var/log/ufw.log` exists:

```bash
sudo ls -l /var/log/ufw.log
```

Add UFW logs to Wazuh agent config if needed:

```bash
sudo nano /var/ossec/etc/ossec.conf
```

Add before the final `</ossec_config>`:

```xml
  <localfile>
    <log_format>syslog</log_format>
    <location>/var/log/ufw.log</location>
  </localfile>
```

Restart the Wazuh agent:

```bash
sudo systemctl restart wazuh-agent
```

Run the Nmap scan again:

```bash
nmap -sV -p 1-1000 192.168.56.102
```

Then search Wazuh for:

```text
UFW
BLOCK
192.168.56.1
```

## Evidence To Capture

- Screenshot of Wazuh evidence: `screenshots/port-scan-alert.png`
- Nmap output
- Source IP
- Target IP
- Ports scanned
- Open services
- Time scan started and ended
- Related Wazuh evidence such as `sshd: connection reset` or UFW firewall logs

## Investigation Questions

- Which ports were open?
- Did the scan target one host or many?
- Was the source IP expected?
- Was the scan followed by login attempts or other activity?
