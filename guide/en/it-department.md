# Quick guide for the IT department

EduWISP runs on four kinds of Debian 13 servers, all installed from the same signed ISO:
**school or family** (the data), **backup** (encrypted archives), **proxy** (the only one with a
public address) and **dashboard** (manages every server, from the internal network only).

## 1. Install

1. Download the ISO from eduwisp.org and verify its signature.
2. Prepare the answers stick (`eduwisp-risposte`, on Linux, Windows or Mac): one stick for every
   server, each recognised by its MAC address.
3. Boot each server from the ISO with the stick plugged in: it installs by itself. Without the
   stick the installer asks the questions on screen.
4. Suggested order: backup → school and family → proxy.

## 2. Connect the servers

With Ansible: remote backup, alert mail, proxy sites, certificates, security logs forwarded to
the backup server. Finally test a backup and a restore.

## 3. Day to day: the dashboard

![All servers at a glance](../../img/dashboard-tutti.jpg)

Disks, services, backups and certificates of every server. From the **Azioni** tab:

![Confirmed actions](../../img/dashboard-azioni.jpg)

- **update packages**, **backup now**, **reload certificate**: one confirmation;
- **restore from a backup**: pick the backup from the list, type the server name, fresh 2FA code;
- **reinstall**: signed ISO, answers file, server name, fresh code, key password.

Restore and reinstall start after 10 minutes, can be cancelled and send an email.

![Restore: choose the backup](../../img/dashboard-ripristina.jpg)

## 4. Remember

- Keep the Borg passphrase, archive key and generated credentials off the servers.
- Requests from authorities are handled in writing only («Autorità e registro» page).
- No paid services: everything is free software.
