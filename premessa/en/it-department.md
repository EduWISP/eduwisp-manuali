# Foreword: installation order

This manual takes the IT administrator from installing the servers to daily work. Install the
servers **in this order**, because each one needs the ones before it.

| Step | Server | Why here |
|---|---|---|
| 0 | **Preparation** | Fixed IP addresses, DNS names, a mail account for alerts, the answers stick. Without them the next steps stop. |
| 1 | **Backup** | The other servers must know, right after install, where to send backups and security logs. It is also the only server never reinstalled from the dashboard. |
| 2 | **School and Family** | The servers holding the data. They connect to the backup at once: first backup and first restore test. |
| 3 | **Proxy** | It owns the only public address and forwards sites to the step 2 servers, so it needs their addresses. Until then the sites are not reachable from the Internet. |
| 4 | **Certificates and DNS** | Let's Encrypt certificates are deployed to servers and proxy already installed; then public names point to the proxy. |
| 5 | **Dashboard** | It reads and manages all the others: install it last, once they all exist, and add its keys to the inventory. |

Each step has its own chapter ending with a check: do not move on until the check passes.

**Rules that always apply**

- Passwords are typed by the administrator; files only hold hashes or encrypted copies.
- Keep the Borg passphrase and archive key and the generated credentials **off** the servers.
- The dashboard and admin ports are reachable **from the internal network only**.
- Every TLS connection verifies the other end, even inside the local network.
