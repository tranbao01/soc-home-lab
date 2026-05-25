# Attack Simulation: Account Discovery

## Purpose

Run common account and group discovery commands to validate Windows and Linux detection coverage.

## Scope

Run only inside your lab endpoints.

## Windows Commands

On the Windows endpoint:

```powershell
whoami
net user
net localgroup administrators
```

Optional new local user simulation:

```powershell
net user testuser Password123! /add
```

Clean up after testing:

```powershell
net user testuser /delete
```

## Linux Commands

On the Ubuntu endpoint:

```bash
whoami
id
sudo -l
cat /etc/passwd
```

Optional new local user simulation:

```bash
sudo useradd testuser
```

Clean up after testing:

```bash
sudo userdel testuser
```

## Expected Result

Wazuh should show discovery command evidence, especially from Windows Sysmon process creation logs.

## Evidence To Capture

- Screenshot of alert: `screenshots/account-discovery-alert.png`
- Hostname
- Username
- Process name
- Command line
- Timestamp
- Parent process

## Investigation Questions

- Were the commands run by a normal user or admin?
- Did discovery follow suspicious PowerShell execution?
- Was a new user created after discovery?
- Was the new user later removed?

