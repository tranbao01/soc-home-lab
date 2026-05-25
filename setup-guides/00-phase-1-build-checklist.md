# Phase 1 Build Checklist

## Goal

Build the lab foundation: Wazuh server, Linux endpoint, Windows endpoint, and a safe attacker VM.

## Before You Start

- [ ] Choose VM platform: `VirtualBox / VMware / Hyper-V`
- [ ] Confirm available host resources: at least `16 GB RAM` recommended for all VMs together
- [ ] Download Ubuntu Server ISO
- [ ] Prepare Windows 10/11 VM installer or existing Windows lab VM
- [ ] Decide whether attacker VM will be Kali or Ubuntu
- [ ] Create project screenshots folder: `screenshots/`

## Network Setup

- [ ] Create host-only or internal lab network
- [ ] Use lab range: `192.168.56.0/24`
- [x] Assign Wazuh server IP: `192.168.56.101`
- [x] Assign Ubuntu endpoint IP: `192.168.56.102`
- [ ] Assign Windows endpoint IP: `192.168.56.30`
- [ ] Assign attacker VM IP: `192.168.56.40`
- [ ] Confirm all lab systems can ping the Wazuh server

## Wazuh Server

- [ ] Create Ubuntu Server VM
- [ ] Follow `setup-guides/00a-create-ubuntu-server-vm-virtualbox.md` if using VirtualBox
- [ ] Allocate `4 vCPU`, `8 GB RAM`, and `50 GB+` disk
- [ ] Set hostname to `wazuh-server`
- [ ] Apply system updates
- [ ] Install Wazuh all-in-one
- [ ] Save dashboard credentials privately
- [x] Confirm dashboard opens at `https://192.168.56.101`
- [ ] Take screenshot: `screenshots/wazuh-dashboard.png`

## Ubuntu Endpoint

- [ ] Create Ubuntu endpoint VM
- [ ] Follow `setup-guides/00b-create-ubuntu-endpoint-vm-virtualbox.md` if using VirtualBox
- [ ] Set hostname to `ubuntu-endpoint`
- [ ] Enable SSH for lab testing
- [ ] Install Wazuh Linux agent
- [ ] Confirm agent is active in Wazuh
- [ ] Confirm `/var/log/auth.log` events are visible

## Windows Endpoint

- [ ] Create Windows endpoint VM
- [ ] Follow `setup-guides/00c-create-windows-endpoint-vm-virtualbox.md` if using VirtualBox
- [ ] Set hostname to `windows-endpoint`
- [ ] Install Wazuh Windows agent
- [ ] Install Sysmon
- [ ] Confirm Windows agent is active in Wazuh
- [ ] Confirm Sysmon events are visible in Wazuh

## Evidence

- [ ] Take screenshot: `screenshots/connected-agents.png`
- [ ] Update `architecture/network-design.md` with final IPs and VM details
- [ ] Update setup guide notes with commands actually used
- [ ] Complete `setup-guides/05-phase-1-validation.md`

## Done When

Phase 1 is complete when:

- Wazuh dashboard is reachable.
- Linux endpoint appears as an active agent.
- Windows endpoint appears as an active agent.
- Sysmon is installed and producing events.
- Connected agents screenshot is saved.
