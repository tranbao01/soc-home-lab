# Create Windows Endpoint VM In VirtualBox

## Goal

Create the `windows-endpoint` VM. This machine will run the Wazuh agent and Sysmon so the lab can detect suspicious PowerShell and account discovery activity.

## VM Settings

| Setting | Value |
| --- | --- |
| Name | `windows-endpoint` |
| OS | Windows 10 or Windows 11 |
| CPU | `2 vCPU` |
| Memory | `4096 MB+` |
| Disk | `60 GB+` |
| Network adapter 1 | NAT |
| Network adapter 2 | Host-only Adapter |

## Step 1: Create The VM

Open VirtualBox and select:

```text
New
```

Use:

```text
Name: windows-endpoint
Type: Microsoft Windows
Version: Windows 10 (64-bit) or Windows 11 (64-bit)
ISO Image: your Windows ISO
```

### If VirtualBox Says The Hard Disk Already Exists

If you see an error like:

```text
Cannot register the hard disk ... because a hard disk ... with UUID already exists
```

VirtualBox has an old `windows-endpoint.vdi` from a previous attempt.

Safest fix:

1. Cancel the new VM wizard.
2. In VirtualBox Manager, check whether `windows-endpoint` already exists in the left VM list.
3. If it exists and you do not need it:
   - Right-click `windows-endpoint`.
   - Select `Remove`.
   - Choose `Delete all files` only if you are sure it is the failed/blank VM.
4. If the VM does not appear, open:

```text
File > Tools > Virtual Media Manager
```

5. Find the old `windows-endpoint.vdi`.
6. Select it and choose `Remove`.
7. If VirtualBox asks, choose `Remove` first. Choose `Delete` only if you are sure it is not needed.
8. Create the VM again.

Alternative safe fix:

Use a new VM name such as:

```text
windows-endpoint-01
```

This creates a different disk path and avoids the duplicate disk name.

## Step 2: Set Hardware

Use:

```text
RAM: 4096 MB minimum
CPU: 2
Disk: 60 GB or more
```

## Step 3: Configure Network

Before starting the VM, open:

```text
windows-endpoint > Settings > Network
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

## Step 4: Install Windows

Start the VM and follow the Windows installer.

Use:

```text
Computer name: windows-endpoint
User account: a local lab account
Password: save privately
```

Do not store the password in this Git repo.

## Step 5: Rename The PC If Needed

In Windows:

```text
Settings > System > About > Rename this PC
```

Set:

```text
windows-endpoint
```

Restart when prompted.

## Step 6: Check Networking

Open PowerShell and run:

```powershell
ipconfig
Test-NetConnection 192.168.56.101 -Port 443
Test-NetConnection 192.168.56.101 -Port 1514
Test-NetConnection 192.168.56.101 -Port 1515
```

Expected:

- A NAT IP for internet access.
- A host-only `192.168.56.x` IP for lab communication.
- Successful connection to Wazuh on port `443`.

## Step 7: Record The IP

Update:

```text
architecture/network-design.md
```

Record the real Windows host-only IP address.

## Step 8: Continue To Wazuh Agent

Next guide:

```text
setup-guides/03-windows-agent-setup.md
```
