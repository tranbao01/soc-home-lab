# Lab Diagram

Use this page to document the final network diagram for the lab.

## Logical Diagram

```text
                    +----------------------+
                    |      Attacker VM     |
                    |  Kali/Ubuntu + Nmap  |
                    |   192.168.56.40      |
                    +----------+-----------+
                               |
                               | Host-only / internal lab network
                               |
        +----------------------+----------------------+
        |                                             |
+-------v--------+                           +--------v--------+
| Ubuntu Endpoint|                           | Windows Endpoint|
| Wazuh Agent    |                           | Wazuh Agent     |
| SSH/Auth Logs  |                           | Sysmon          |
| 192.168.56.20  |                           | 192.168.56.30   |
+-------+--------+                           +--------+--------+
        |                                             |
        +----------------------+----------------------+
                               |
                      +--------v---------+
                      |   Wazuh Server   |
                      | Manager/Dashboard|
                      | 192.168.56.10    |
                      +------------------+
```

## Screenshots

Add the final network diagram image here if you create one:

```markdown
![Lab diagram](../screenshots/lab-diagram.png)
```

## Notes

- Keep all attack simulations inside the lab network.
- Do not scan or test systems you do not own or have explicit permission to test.
- Record final hostnames, IP addresses, operating systems, and agent names in `network-design.md`.

