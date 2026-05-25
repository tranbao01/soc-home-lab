# Wazuh Server Setup

## Goal

Deploy a Wazuh server that receives endpoint logs and displays alerts in the Wazuh dashboard.

## System Details

| Field | Value |
| --- | --- |
| Hostname | `wazuh-server` |
| OS | `Ubuntu Server 24.04 LTS` |
| IP address | `192.168.56.101` |
| Wazuh version | `4.14 - confirm during install` |
| Install method | `Wazuh quickstart all-in-one` |

## Recommended VM Resources

For the version 1 lab, use the Wazuh all-in-one quickstart deployment.

| Resource | Value |
| --- | --- |
| CPU | `4 vCPU` |
| RAM | `8 GiB` |
| Storage | `50 GB+` |

## Installation Notes

The Wazuh quickstart installs the Wazuh server, Wazuh indexer, and Wazuh dashboard on the same host.

## Step-by-Step Build

### 1. Create the VM

Create a new Ubuntu Server VM with these settings:

| Setting | Value |
| --- | --- |
| Name | `wazuh-server` |
| OS | Ubuntu Server 24.04 LTS |
| CPU | `4 vCPU` |
| Memory | `8 GB` |
| Disk | `50 GB` or more |
| Network adapter 1 | NAT, for internet access during install |
| Network adapter 2 | Host-only/internal lab network |

If your computer struggles with RAM, you can try `6 GB`, but `8 GB` is the better target.

### 2. Install Ubuntu Server

During the Ubuntu install:

- Set hostname to `wazuh-server`.
- Create a normal admin user.
- Install OpenSSH server if the installer offers it.
- Use the full disk for this lab VM.
- Reboot when installation finishes.

### 3. Update Ubuntu

After logging into the VM:

```bash
sudo apt update
sudo apt upgrade -y
sudo reboot
```

### 4. Confirm Network Access

After reboot:

```bash
ip addr
ping -c 4 8.8.8.8
ping -c 4 google.com
```

Record the lab IP address in:

```text
../architecture/network-design.md
```

For this project, the planned Wazuh server lab IP is:

```text
192.168.56.101
```

### 5. Install Wazuh

Current quickstart flow:

```bash
curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh
sudo bash ./wazuh-install.sh -a
```

Record the real command you used, the Wazuh version, and any generated dashboard credentials in a private location. Do not commit passwords or API keys to GitHub.

The install can take several minutes.

### 6. Save The Login Details Privately

At the end, Wazuh prints something similar to:

```text
User: admin
Password: <ADMIN_PASSWORD>
```

Save the password somewhere private. Do not put the password in this repo.

To print generated Wazuh passwords again on the server:

```bash
sudo tar -O -xvf wazuh-install-files.tar wazuh-install-files/wazuh-passwords.txt
```

### 7. Open The Dashboard

From your Windows browser, open:

```text
https://192.168.56.101
```

If the browser shows a certificate warning, that is expected for this lab. Continue to the site and log in with:

```text
Username: admin
Password: the generated password
```

After installation, Wazuh recommends disabling package repository updates to prevent accidental version changes in the lab:

```bash
sudo sed -i "s/^deb /#deb /" /etc/apt/sources.list.d/wazuh.list
sudo apt update
```

### 8. Verify Services

Run:

```bash
sudo systemctl status wazuh-manager --no-pager
sudo systemctl status wazuh-dashboard --no-pager
sudo systemctl status filebeat --no-pager
```

All three should show as active or running.

### 9. Take Evidence Screenshot

Save a screenshot of the dashboard as:

```text
../screenshots/wazuh-dashboard.png
```

Then update:

```text
project-log.md
setup-guides/00-phase-1-build-checklist.md
```

## Validation

Confirm these items:

- [ ] Wazuh manager service is running.
- [ ] Wazuh dashboard is reachable in a browser.
- [ ] Agent enrollment service is available.
- [ ] Admin login works.
- [ ] VM snapshot taken after successful dashboard login.

Useful checks:

```bash
sudo systemctl status wazuh-manager
sudo systemctl status wazuh-dashboard
sudo systemctl status filebeat
```

Dashboard URL:

```text
https://192.168.56.101
```

## Troubleshooting: Dashboard Times Out

If `https://192.168.56.101` takes too long to respond, check these items in order.

### 1. Confirm Wazuh Is Installed

If you have only installed Ubuntu Server, the Wazuh dashboard will not exist yet.

Run this on the Ubuntu VM:

```bash
sudo systemctl status wazuh-dashboard --no-pager
```

If it says the service cannot be found, install Wazuh first:

```bash
curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh
sudo bash ./wazuh-install.sh -a
```

### 2. Confirm The VM's Real IP Address

Run this on the Ubuntu VM:

```bash
ip addr
```

Look for an address like:

```text
192.168.56.x
```

If the VM does not show `192.168.56.101`, use the IP address it actually shows in the browser, or set the static IP later.

### 3. Confirm Windows Can Reach The VM

Run this in Windows PowerShell:

```powershell
ping 192.168.56.101
Test-NetConnection 192.168.56.101 -Port 443
```

If ping fails, check the VirtualBox network settings:

```text
VM Settings > Network
Adapter 1: NAT
Adapter 2: Host-only Adapter
```

### 4. Confirm Wazuh Services Are Running

Run this on the Ubuntu VM:

```bash
sudo systemctl status wazuh-manager --no-pager
sudo systemctl status wazuh-dashboard --no-pager
sudo systemctl status filebeat --no-pager
```

If a service is stopped:

```bash
sudo systemctl restart wazuh-manager
sudo systemctl restart wazuh-dashboard
sudo systemctl restart filebeat
```

### 5. Check Local Access From The VM

Run this on the Ubuntu VM:

```bash
curl -k https://localhost
```

If localhost works but Windows cannot access it, the issue is networking, not Wazuh.

## Troubleshooting: `[API connection] API is down`

If the Wazuh dashboard opens but shows:

```text
[API connection] API is down
```

the dashboard is running, but it cannot connect to the Wazuh API. The API is provided by the Wazuh manager.

### 1. Check Wazuh Services

On `wazuh-server`:

```bash
sudo systemctl status wazuh-manager --no-pager
sudo systemctl status wazuh-dashboard --no-pager
sudo systemctl status wazuh-indexer --no-pager
sudo systemctl status filebeat --no-pager
```

If `wazuh-manager` is stopped, start it:

```bash
sudo systemctl restart wazuh-manager
```

Then restart the dashboard:

```bash
sudo systemctl restart wazuh-dashboard
```

### 2. Check The API Port

On `wazuh-server`:

```bash
sudo ss -lntp | grep 55000
```

Expected:

```text
LISTEN ... :55000
```

If nothing is listening on `55000`, the manager/API is not running correctly.

### 3. Test The API Locally

On `wazuh-server`:

```bash
curl -k https://localhost:55000
```

Expected:

```text
{"data": ...}
```

or an authentication-related response. Any response is better than connection refused.

### 4. Check Manager Logs

On `wazuh-server`:

```bash
sudo tail -100 /var/ossec/logs/ossec.log
```

Look for API, authentication, certificate, or startup errors.

### 5. Restart The Wazuh Stack

If the services are confused after reboot:

```bash
sudo systemctl restart wazuh-manager
sudo systemctl restart wazuh-indexer
sudo systemctl restart filebeat
sudo systemctl restart wazuh-dashboard
```

Wait one or two minutes, then refresh:

```text
https://192.168.56.101
```

### 6. Confirm Disk Space

If the VM disk is full, services may fail:

```bash
df -h
```

If `/` is near `100%`, free space before continuing.

## Evidence

Add screenshots:

```markdown
![Wazuh dashboard](../screenshots/wazuh-dashboard.png)
```

## Issues Encountered

| Issue | Cause | Fix |
| --- | --- | --- |
| `TBD` | `TBD` | `TBD` |

## References

- Wazuh quickstart: https://documentation.wazuh.com/current/quickstart.html
