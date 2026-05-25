# Create Ubuntu Server VM In VirtualBox

## Goal

Create the `wazuh-server` virtual machine that will run the Wazuh manager, indexer, and dashboard.

This guide assumes you are using VirtualBox on Windows.

## What You Need

- VirtualBox installed on Windows.
- Ubuntu Server ISO downloaded.
- At least `8 GB RAM` available for the Wazuh VM.
- At least `50 GB` free disk space.

Use Ubuntu Server `24.04 LTS` for this lab.

## Step 1: Download Ubuntu Server ISO

Download Ubuntu Server from:

```text
https://ubuntu.com/download/server
```

Choose the latest Ubuntu Server `24.04 LTS` ISO.

Do not double-click the ISO in Windows. You do not need to open or run it. VirtualBox will attach the ISO as virtual installation media.

### If Windows Smart App Control Blocks The ISO

If Smart App Control blocks you when you try to open the ISO, use this safer path:

1. Confirm the ISO came from the official Ubuntu download page.
2. Do not double-click the ISO.
3. Open VirtualBox.
4. Create the VM.
5. In the VM setup, choose the ISO from VirtualBox's `ISO Image` selector.

If VirtualBox still cannot use the ISO:

1. Right-click the ISO file in File Explorer.
2. Select `Properties`.
3. On the `General` tab, look for `Unblock` near the bottom.
4. Tick `Unblock`, then select `Apply`.
5. Try selecting the ISO in VirtualBox again.

PowerShell alternative:

```powershell
Unblock-File "C:\Path\To\ubuntu-server.iso"
```

Do not disable Smart App Control just for this lab unless you understand the tradeoff. Once turned off, it may require resetting Windows to turn it back on.

## Step 2: Open VirtualBox

Open Oracle VirtualBox, then select:

```text
New
```

## Step 3: Name The VM

Use these settings:

| Setting | Value |
| --- | --- |
| Name | `wazuh-server` |
| Folder | Choose where you store your VMs |
| ISO Image | Select the Ubuntu Server ISO |
| Type | `Linux` |
| Version | `Ubuntu (64-bit)` |

If VirtualBox offers unattended installation, you can use it, but manual installation is easier to understand for a security lab.

## Step 4: Set Hardware

Use:

| Resource | Value |
| --- | --- |
| Base Memory | `8192 MB` |
| Processors | `4 CPU` |

If your laptop has limited memory, try `6144 MB`, but Wazuh works better with `8192 MB`.

## Step 5: Create Virtual Disk

Use:

| Setting | Value |
| --- | --- |
| Disk size | `50 GB` or more |
| Disk type | `VDI` |
| Allocation | Dynamically allocated |

## Step 6: Configure Network

Open the VM settings before starting it:

```text
Settings > Network
```

Recommended setup:

| Adapter | Setting | Purpose |
| --- | --- | --- |
| Adapter 1 | NAT | Internet access for updates and Wazuh install |
| Adapter 2 | Host-only Adapter | Lab network for endpoints |

For Adapter 2:

```text
Enable Network Adapter
Attached to: Host-only Adapter
Name: VirtualBox Host-Only Ethernet Adapter
```

If you do not see a host-only adapter:

```text
Tools > Network > Host-only Networks > Create
```

## Step 7: Start The VM

Select the VM and click:

```text
Start
```

The Ubuntu Server installer should boot from the ISO.

## Step 8: Install Ubuntu Server

Use these installation choices:

| Installer Screen | What To Choose |
| --- | --- |
| Language | English |
| Keyboard | Your keyboard layout |
| Installation type | Ubuntu Server |
| Network | Keep default during install |
| Proxy | Leave blank unless needed |
| Mirror | Default |
| Storage | Use entire disk |
| Profile hostname | `wazuh-server` |
| Username | Your admin username |
| SSH setup | Install OpenSSH server |
| Featured snaps | None required |

When the installer finishes, select:

```text
Reboot Now
```

If prompted, remove the ISO from the virtual optical drive and press Enter.

## Step 9: Log In And Update

Log in with the user you created.

Run:

```bash
sudo apt update
sudo apt upgrade -y
sudo reboot
```

## Step 10: Check IP Addresses

After reboot:

```bash
ip addr
```

You should usually see two network interfaces:

- One NAT interface for internet.
- One host-only interface for the lab.

Also test internet:

```bash
ping -c 4 google.com
```

### If You Only See `127.0.0.1`

`127.0.0.1` is the loopback address. If it is the only IP address shown, the Ubuntu VM does not currently have a working network adapter.

Shut down the VM:

```bash
sudo poweroff
```

In VirtualBox, open:

```text
wazuh-server > Settings > Network
```

Check Adapter 1:

```text
Enable Network Adapter: checked
Attached to: NAT
Cable Connected: checked
```

Check Adapter 2:

```text
Enable Network Adapter: checked
Attached to: Host-only Adapter
Name: VirtualBox Host-Only Ethernet Adapter
Cable Connected: checked
```

Start the VM again and run:

```bash
ip -br addr
ip route
```

Expected result:

```text
lo        UNKNOWN   127.0.0.1/8
enp0s3    UP        10.0.2.x/24
enp0s8    UP        192.168.56.x/24
```

The interface names may be different. That is okay.

If the adapters appear but still do not get IP addresses, try:

```bash
sudo dhclient -v
ip -br addr
```

If `dhclient` is not installed, continue with the Netplan static IP step below.

## Step 11: Set Static Lab IP Later

For the project, the planned Wazuh server lab IP is:

```text
192.168.56.10
```

You can set this after Ubuntu is installed and the host-only adapter is visible.

### Optional: Set Static Host-Only IP With Netplan

First identify the host-only interface:

```bash
ip -br addr
```

Usually:

- NAT interface has `10.0.2.x`
- Host-only interface has `192.168.56.x`
- If host-only has no IP, it may still appear as an interface such as `enp0s8`

Open the Netplan file:

```bash
ls /etc/netplan
sudo nano /etc/netplan/00-installer-config.yaml
```

Example configuration:

```yaml
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: true
    enp0s8:
      addresses:
        - 192.168.56.10/24
```

Replace `enp0s3` and `enp0s8` with your real interface names.

Apply the config:

```bash
sudo netplan apply
ip -br addr
```

Then test from Windows PowerShell:

```powershell
ping 192.168.56.10
```

## Step 12: Ready For Wazuh

When Ubuntu is installed, updated, and has internet access, continue with:

```text
setup-guides/01-wazuh-server-setup.md
```

## Evidence To Record

Update:

```text
project-log.md
architecture/network-design.md
setup-guides/00-phase-1-build-checklist.md
```

Record:

- VM platform.
- Ubuntu version.
- Hostname.
- CPU, RAM, and disk.
- NAT IP.
- Host-only lab IP.
