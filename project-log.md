# Project Log

Use this file as the working journal for the SOC home lab. Keep entries short and evidence-focused.

## 2026-05-14

### Started Project

- Created the `soc-home-lab` repository structure.
- Added architecture, setup, detection, attack simulation, incident report, and script folders.
- Added Phase 1 build checklist.
- Set default lab network to `192.168.56.0/24`.
- Set default Wazuh server IP to `192.168.56.10`.
- Set default Ubuntu endpoint IP to `192.168.56.20`.
- Set default Windows endpoint IP to `192.168.56.30`.
- Set default attacker VM IP to `192.168.56.40`.

### Current Decision Needed

Choose the virtualization platform:

- `VirtualBox`



### Next Action

Create the host-only lab network and build the `wazuh-server` VM.

## 2026-05-16

### Wazuh Dashboard Reachable

- Confirmed Wazuh dashboard is accessible at `https://192.168.56.101`.
- Updated project documentation to use the real Wazuh server IP.

### Next Action

Save a dashboard screenshot, then connect the Ubuntu endpoint as the first Wazuh agent.

### Ubuntu Endpoint IP Confirmed

- Confirmed `ubuntu-endpoint` host-only IP is `192.168.56.102`.
- Updated SSH brute-force simulation target to `192.168.56.102`.

## 2026-05-23

### Wazuh API Restored

- Encountered `[API connection] API is down` in the Wazuh dashboard.
- Used Wazuh service checks and restart steps from `setup-guides/01-wazuh-server-setup.md`.
- Confirmed the dashboard works again after API recovery.

### Next Action

Verify active agents from the dashboard and CLI, then continue detection testing.

### SSH Brute-Force Alert Captured

- Captured Wazuh SSH brute-force evidence for `ubuntu-endpoint`.
- Observed rule `5712` with level `10`: `sshd: brute force trying to get access to the system. Non existent user.`
- Observed supporting rules `5710`, `5503`, and `2502`.
- Updated `incident-reports/incident-001-ssh-bruteforce.md`.

### Next Action

Expand one SSH alert in Wazuh to record `data.srcip`, attempted username, and raw `full_log` evidence.

### SSH Event Details Added

- Confirmed SSH source IP: `192.168.56.1`.
- Confirmed attempted username: `fakeuser`.
- Confirmed decoder: `sshd`.
- Recorded raw log evidence showing failed password for invalid user `fakeuser`.

### Port Scan Evidence Added

- Ran Nmap `7.99` service/version scan against `192.168.56.102`.
- Confirmed target host was up with `0.0054s` latency.
- Identified `22/tcp` open running OpenSSH `10.2p1 Ubuntu 2ubuntu3.2`.
- Confirmed `999` filtered TCP ports.
- Updated `incident-reports/incident-002-port-scan.md`.

### Account Discovery Evidence Added

- Confirmed Windows Sysmon Event ID `1` for `net user` activity.
- Recorded Wazuh rule `92031`: `Discovery activity executed`.
- Confirmed MITRE mapping `T1087 - Account Discovery`.
- Updated `incident-reports/incident-004-account-discovery.md`.

### Suspicious PowerShell Evidence Added

- Confirmed Windows Sysmon Event ID `1` for PowerShell process creation.
- Recorded command line: `powershell.exe -NoProfile -ExecutionPolicy Bypass`.
- Recorded Wazuh rule `92027`: `Powershell process spawned powershell instance`.
- Confirmed MITRE mapping `T1059.001 - PowerShell`.
- Updated `incident-reports/incident-003-suspicious-powershell.md`.
