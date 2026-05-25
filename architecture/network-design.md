# Network Design

## Network Summary

| Field | Value |
| --- | --- |
| Virtualization platform | `VirtualBox` |
| Lab network type | `Host-only network for lab traffic, NAT if updates are needed` |
| Network range | `192.168.56.0/24` |
| Subnet mask | `255.255.255.0` |
| DNS | `Use NAT/default DNS for updates, lab IPs for endpoint communication` |
| Internet access | `Allowed only for installation and updates` |
| Timezone | `Australia/Sydney` |

## Build Assumptions

These defaults are safe for version 1 of the lab. Replace them if your VM platform uses a different host-only range.

- Use a private host-only network so attack simulations stay inside the lab.
- Give the Wazuh server a static IP address first.
- Give endpoints static IP addresses or DHCP reservations so alerts are easy to investigate.
- Take a VM snapshot after each major install milestone.
- Store passwords locally in your password manager or private notes, not in this Git repo.

## Systems

| Hostname | Role | OS | CPU | RAM | Disk | IP Address | Wazuh Agent ID | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `wazuh-server` | SIEM manager | Ubuntu Server 24.04 LTS | `4 vCPU` | `8 GB` | `50 GB+` | `192.168.56.101` | N/A | Wazuh manager, indexer, and dashboard |
| `ubuntu-endpoint` | Linux endpoint | Ubuntu Server/Desktop 24.04 LTS | `2 vCPU` | `2-4 GB` | `25 GB+` | `192.168.56.102` | `TBD` | SSH and auth log monitoring |
| `windows-endpoint` | Windows endpoint | Windows 10/11 | `2 vCPU` | `4 GB+` | `60 GB+` | `192.168.56.30` | `TBD` | Sysmon and Wazuh agent |
| `attacker-vm` | Attack simulation | Kali Linux or Ubuntu | `2 vCPU` | `2-4 GB` | `25 GB+` | `192.168.56.40` | N/A | Nmap and SSH attempts |

## Build Order

1. Create the host-only lab network.
2. Build `wazuh-server`.
3. Install Wazuh all-in-one on `wazuh-server`.
4. Build `ubuntu-endpoint` and connect it to Wazuh.
5. Build `windows-endpoint`, install Sysmon, and connect it to Wazuh.
6. Build or prepare `attacker-vm`.
7. Take screenshots of connected agents.
8. Run one detection scenario at a time.

## Ports

| System | Port | Purpose | Exposure |
| --- | --- | --- | --- |
| Wazuh server | `1514/tcp,udp` | Agent event collection | Lab only |
| Wazuh server | `1515/tcp` | Agent enrollment | Lab only |
| Wazuh server | `443/tcp` | Wazuh dashboard | Admin only |
| Wazuh server | `55000/tcp` | Wazuh API | Admin only |
| Ubuntu endpoint | `22/tcp` | SSH testing | Lab only |

## Connectivity Checks

Run these checks after assigning IP addresses.

From the Wazuh server:

```bash
ping -c 4 192.168.56.102
ping -c 4 192.168.56.30
```

From the Ubuntu endpoint:

```bash
ping -c 4 192.168.56.101
```

From the Windows endpoint:

```powershell
Test-NetConnection 192.168.56.101 -Port 1514
Test-NetConnection 192.168.56.101 -Port 1515
Test-NetConnection 192.168.56.101 -Port 443
```

## Security Boundaries

- The attacker VM is only used against lab endpoints.
- The lab should use a host-only or isolated network where possible.
- Public IP addresses and third-party systems must not be targeted.
- Scanning, brute-force simulation, and suspicious command testing must stay inside `192.168.56.0/24`.

## Snapshot Plan

| Snapshot | When To Take It | Why |
| --- | --- | --- |
| `clean-os-installed` | After each OS install and update | Easy rollback before tools |
| `wazuh-installed` | After Wazuh dashboard login works | Preserve working SIEM |
| `agents-connected` | After Linux and Windows agents are active | Preserve known-good telemetry |
| `before-attack-sims` | Before running detections | Easy reset before testing |

## Change Log

| Date | Change | Notes |
| --- | --- | --- |
| `2026-05-14` | Initial design | Created baseline network plan |
| `2026-05-14` | Phase 1 build sheet | Added host sizing, build order, connectivity checks, and snapshot plan |
| `2026-05-16` | Wazuh dashboard reachable | Updated Wazuh server IP to `192.168.56.101` |
| `2026-05-16` | Ubuntu endpoint IP confirmed | Updated Ubuntu endpoint IP to `192.168.56.102` |
