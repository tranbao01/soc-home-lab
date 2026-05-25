# Create Ubuntu Endpoint VM In VirtualBox

## Goal

Create the `ubuntu-endpoint` VM. This machine will be monitored by Wazuh and used for Linux detection scenarios such as SSH failed logins and account activity.

This is different from the `wazuh-server` VM.

## VM Settings

| Setting | Value |
| --- | --- |
| Name | `ubuntu-endpoint` |
| OS | Ubuntu Server 24.04 LTS or Ubuntu Desktop |
| CPU | `2 vCPU` |
| Memory | `2048-4096 MB` |
| Disk | `25 GB+` |
| Network adapter 1 | NAT |
| Network adapter 2 | Host-only Adapter |

## Step 1: Create The VM

Open VirtualBox and select:

```text
New
```

Use:

```text
Name: ubuntu-endpoint
Type: Linux
Version: Ubuntu (64-bit)
ISO Image: Ubuntu Server ISO
```

If VirtualBox offers unattended installation, you can use it. Make sure you know the username and password.

Recommended profile:

```text
Username: ubuntuuser
Hostname: ubuntu-endpoint
Password: save privately
```

## Step 2: Set Hardware

Use:

```text
RAM: 2048 MB minimum, 4096 MB preferred
CPU: 2
Disk: 25 GB or more
```

## Step 3: Configure Network

Before starting the VM, open:

```text
ubuntu-endpoint > Settings > Network
```

Set Adapter 1:

```text
Enable Network Adapter: checked
Attached to: NAT
Cable Connected: checked
```

Set Adapter 2:

```text
Enable Network Adapter: checked
Attached to: Host-only Adapter
Name: VirtualBox Host-Only Ethernet Adapter
Cable Connected: checked
```

## Step 4: Install Ubuntu

Start the VM and install Ubuntu.

Use:

| Installer Screen | What To Choose |
| --- | --- |
| Hostname | `ubuntu-endpoint` |
| Username | `ubuntuuser` or your chosen username |
| SSH setup | Install OpenSSH server |
| Storage | Use entire virtual disk |
| Featured snaps | None required |

## Step 5: Update The System

After installation and reboot:

```bash
sudo apt update
sudo apt upgrade -y
sudo reboot
```

## Step 6: Check Networking

After reboot:

```bash
ip -br addr
ping -c 4 google.com
ping -c 4 192.168.56.101
```

Expected:

- A NAT IP, often `10.0.2.x`
- A host-only IP, often `192.168.56.x`
- Successful ping to the Wazuh server at `192.168.56.101`

## Step 7: Record The IP

Update:

```text
architecture/network-design.md
```

If the endpoint gets a DHCP address such as `192.168.56.102`, record that. You can set a static IP later if needed.

## Step 8: Continue To Agent Install

Next guide:

```text
setup-guides/02-linux-agent-setup.md
```

Use the Wazuh dashboard to generate the Linux agent install command for this endpoint.

