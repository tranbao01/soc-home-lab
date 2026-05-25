# Attack Simulation: SSH Brute Force

## Purpose

Generate multiple failed SSH login attempts against the Ubuntu endpoint to validate Wazuh SSH brute-force detection.

## Scope

Only run this against your own lab endpoint.

| Field | Value |
| --- | --- |
| Attacker VM | `192.168.56.40` |
| Target Linux endpoint | `192.168.56.102` |
| Target service | SSH |

## Commands

From the attacker VM:

```bash
ssh fakeuser@192.168.56.102
ssh admin@192.168.56.102
ssh root@192.168.56.102
ssh test@192.168.56.102
ssh ubuntu@192.168.56.102
```

Enter an incorrect password each time.

## Expected Result

Wazuh should generate an alert for repeated failed SSH authentication attempts.

## How To Search In Wazuh

In Wazuh:

1. Open `Threat Hunting`.
2. Select the `ubuntu-endpoint` agent.
3. Click the `Events` tab, not only the `Dashboard` tab.
4. Set time range to `Last 15 minutes` or `Last 1 hour`.
5. First search with no text filter and only the endpoint selected.
6. Then try these searches:

```text
sshd
Failed password
authentication
rule.description: *SSH*
```

If no results appear, generate a fresh failed SSH login and click `Refresh`.

## Troubleshooting No Results

### 1. Confirm SSH Is Running On The Endpoint

On `ubuntu-endpoint`:

```bash
sudo systemctl status ssh --no-pager
```

If SSH is missing or stopped:

```bash
sudo apt update
sudo apt install -y openssh-server
sudo systemctl enable ssh
sudo systemctl start ssh
```

### 2. Confirm Failed Logins Are Reaching Ubuntu

On `ubuntu-endpoint`, run:

```bash
sudo tail -f /var/log/auth.log
```

Keep that running. From Windows PowerShell, run:

```powershell
ssh fakeuser@192.168.56.102
```

Enter the wrong password.

Expected in `/var/log/auth.log`:

```text
Failed password for invalid user fakeuser
```

If this does not appear, Wazuh cannot alert yet because Ubuntu is not logging the SSH attempt.

### 3. Confirm Wazuh Agent Is Running

On `ubuntu-endpoint`:

```bash
sudo systemctl status wazuh-agent --no-pager
sudo tail -n 50 /var/ossec/logs/ossec.log
```

### 4. Add `/var/log/auth.log` To Wazuh Agent Config

Check whether Wazuh is monitoring authentication logs:

```bash
sudo grep -n "auth.log" /var/ossec/etc/ossec.conf
```

If there is no output, edit the config:

```bash
sudo nano /var/ossec/etc/ossec.conf
```

Add this block before the final `</ossec_config>` line:

```xml
  <localfile>
    <log_format>syslog</log_format>
    <location>/var/log/auth.log</location>
  </localfile>
```

Save and exit:

```text
Ctrl+O, Enter, Ctrl+X
```

Restart the agent:

```bash
sudo systemctl restart wazuh-agent
sudo systemctl status wazuh-agent --no-pager
```

Then create one fresh failed SSH login and refresh Wazuh.

If `/var/log/auth.log` does not exist:

```bash
sudo apt update
sudo apt install -y rsyslog
sudo systemctl enable rsyslog
sudo systemctl start rsyslog
```

### 5. Confirm The Agent Started Reading `auth.log`

On `ubuntu-endpoint`:

```bash
sudo grep -i "auth.log\|error\|connected\|server" /var/ossec/logs/ossec.log | tail -50
```

Look for evidence that the agent connected to the manager and no XML/config errors were reported after restarting the agent.

If you edited XML and the agent fails to start, reopen:

```bash
sudo nano /var/ossec/etc/ossec.conf
```

Make sure the `localfile` block is inside the main `<ossec_config>` block and before the final `</ossec_config>`.

### 6. Check Whether The Wazuh Manager Receives The Alert

On `wazuh-server`, run:

```bash
sudo tail -f /var/ossec/logs/alerts/alerts.log
```

While that is running, create a fresh failed SSH login from Windows PowerShell:

```powershell
ssh fakeuser@192.168.56.102
```

If an SSH alert appears in `alerts.log`, Wazuh is detecting it and the remaining issue is dashboard search/indexing.

If nothing appears in `alerts.log`, the issue is still endpoint collection or rule matching.

### If It Appears In `alerts.log` But Not The Web UI

This means detection works, but the dashboard search/index view has not shown it yet.

Try:

1. In Wazuh, open `Threat Hunting`.
2. Select the `Events` tab.
3. Set time range to `Last 24 hours`.
4. Remove all search text.
5. Remove restrictive filters such as agent filters if needed.
6. Click `Refresh`.

Then search for one of these:

```text
rule.id: <rule-id-from-alerts.log>
agent.name: "ubuntu-endpoint"
data.srcip: "<source-ip-from-alerts.log>"
Failed password
sshd
```

If the event is still missing, check indexer and Filebeat on `wazuh-server`:

```bash
sudo systemctl status filebeat --no-pager
sudo systemctl status wazuh-indexer --no-pager
sudo filebeat test output
```

Restart Filebeat if needed:

```bash
sudo systemctl restart filebeat
```

Then wait one minute and refresh the dashboard.

### If Nothing Appears On The Wazuh Server

Run these checks in order.

On `wazuh-server`, confirm the manager sees the agent:

```bash
sudo /var/ossec/bin/agent_control -l
sudo /var/ossec/bin/agent_control -i 001
```

Expected:

```text
ubuntu-endpoint = Active
```

On `ubuntu-endpoint`, confirm the agent is running:

```bash
sudo /var/ossec/bin/wazuh-control status
sudo systemctl status wazuh-agent --no-pager
```

Confirm the endpoint can reach the manager event port:

```bash
nc -vz 192.168.56.101 1514
```

If `nc` is missing:

```bash
sudo apt update
sudo apt install -y netcat-openbsd
nc -vz 192.168.56.101 1514
```

Confirm there are no config errors:

```bash
sudo tail -50 /var/ossec/logs/ossec.log
```

Confirm the localfile block is present and correctly placed:

```bash
sudo grep -n -A3 -B2 "auth.log" /var/ossec/etc/ossec.conf
```

After fixing anything, restart the agent:

```bash
sudo systemctl restart wazuh-agent
```

Then generate fresh SSH failures again.

### If Agent Is Active And Port 1514 Works But No Alert Appears

At this point, test parsing and log collection separately.

On `ubuntu-endpoint`, generate one fresh failed SSH login, then copy the newest SSH log line:

```bash
sudo tail -20 /var/log/auth.log
```

Look for a line similar to:

```text
Failed password for invalid user fakeuser from <source-ip> port <port> ssh2
```

On `wazuh-server`, run Wazuh logtest:

```bash
sudo /var/ossec/bin/wazuh-logtest
```

Paste the failed SSH log line and press Enter.

Expected:

```text
Phase 3: Completed filtering
rule id: ...
description: ...
```

If logtest triggers a rule, Wazuh can parse the log. The issue is endpoint log collection.

On `ubuntu-endpoint`, check whether logcollector is reading `auth.log`:

```bash
sudo grep -i "auth.log\|logcollector\|localfile\|error" /var/ossec/logs/ossec.log | tail -100
```

Then confirm the `localfile` block:

```bash
sudo grep -n -A4 -B2 "auth.log" /var/ossec/etc/ossec.conf
```

The block should look like:

```xml
  <localfile>
    <log_format>syslog</log_format>
    <location>/var/log/auth.log</location>
  </localfile>
```

Restart the full agent service after changes:

```bash
sudo systemctl restart wazuh-agent
```

### 7. Generate Enough Failures For Correlation

Some Wazuh SSH brute-force rules need multiple failures before a higher-confidence alert appears. From Windows PowerShell, run:

```powershell
ssh fakeuser@192.168.56.102
ssh admin@192.168.56.102
ssh root@192.168.56.102
ssh test@192.168.56.102
ssh ubuntu@192.168.56.102
ssh guest@192.168.56.102
ssh support@192.168.56.102
```

Use a wrong password each time.

### 8. Search Without The `ssh` Filter First

In Wazuh, remove the text search and use:

```text
Agent: ubuntu-endpoint
Time range: Last 1 hour
Tab: Events
```

Then search inside the results for SSH-related fields.

## Evidence To Capture

- Screenshot of Wazuh alert: `screenshots/ssh-bruteforce-alert.png`
- Source IP
- Attempted usernames
- Target hostname
- Alert rule ID and description
- Any later successful login from the same source IP

## Investigation Questions

- Did all failed attempts come from the same source IP?
- Were multiple usernames attempted?
- Was there a successful login after the failures?
- Was the source IP expected in the lab?
