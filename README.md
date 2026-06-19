# WindowsServerManager

A Python toolkit that generates **PowerShell scripts** for Windows Server administration.  
Covers Active Directory, DHCP, DNS, File Shares, Firewall, and Security Audit.

Built for **BUT Réseaux & Télécommunications** students.

---

## Features

- **Active Directory** — Domain promotion, OUs, users, groups (PS1)
- **DHCP** — Scope, options, exclusions, reservations (PS1)
- **DNS** — Forward/reverse zones, A, CNAME records, forwarders (PS1)
- **Network Shares** — SMB shares with NTFS + share permissions (PS1)
- **Windows Firewall** — Custom inbound rules with profiles (PS1)
- **Security Audit** — 10-point audit (updates, firewall, accounts, RDP, Defender, SMBv1…)

---

## Architecture

```
windows-server-manager/
├── main.py                          # CLI entry point
├── core/
│   └── models.py                    # Dataclasses (ServerInfo, ADConfig, DHCPConfig…)
├── generators/
│   ├── ps_ad_install.ps1            # AD DS installation script (static template)
│   ├── ad_generator.py              # → AD_Install.ps1 + AD_Objects.ps1
│   ├── dhcp_generator.py            # → DHCP.ps1
│   ├── dns_generator.py             # → DNS.ps1
│   ├── shares_generator.py          # → Shares.ps1
│   └── firewall_generator.py        # → Firewall.ps1
├── audit/
│   └── auditor.py                   # → SecurityAudit.ps1
└── output/                          # Generated scripts (auto-created)
```

---

## Usage

```bash
# Generate all PowerShell config scripts
python main.py --generate

# Generate security audit script
python main.py --audit

# Generate everything
python main.py --all

# Custom output directory
python main.py --all --output C:\Scripts
```

---

## Generated scripts (example for SRV-DC01)

| File | Description |
|------|-------------|
| `SRV-DC01_AD_Install.ps1` | Install AD DS + promote to DC |
| `SRV-DC01_AD_Objects.ps1` | Create OUs, users, groups |
| `SRV-DC01_DHCP.ps1` | DHCP scope, options, reservations |
| `SRV-DC01_DNS.ps1` | DNS zones + A/CNAME records |
| `SRV-DC01_Shares.ps1` | SMB shares with NTFS permissions |
| `SRV-DC01_Firewall.ps1` | Windows Firewall rules |
| `SRV-DC01_SecurityAudit.ps1` | 10-point security audit → CSV |

---

## Security Audit checks

| Check | What it verifies |
|-------|-----------------|
| Windows Updates | Pending updates via COM object |
| Windows Firewall | All 3 profiles enabled |
| Administrator account | Default account disabled/renamed |
| Guest account | Must be disabled |
| Password policy | Minimum length, history |
| RDP / NLA | NLA must be enabled |
| Windows Defender | Enabled + real-time protection |
| SMBv1 | Must be disabled (WannaCry) |
| Audit policies | Logon success/failure logging |
| Open ports | Risky ports (Telnet, FTP, NetBIOS…) |

---

## Requirements

- **Python 3.10+** (to generate the scripts)
- **Windows Server 2019/2022** (to run the generated PS1 scripts)
- **PowerShell 5.1+**
- Run generated scripts as **Administrator**

```powershell
Set-ExecutionPolicy Bypass -Scope Process
.\SRV-DC01_AD_Install.ps1
```

---

## Skills demonstrated (BUT R&T)

- Active Directory (AD DS, OUs, users, groups, GPO concepts)
- DHCP Windows Server (scopes, options, reservations)
- DNS Windows Server (zones, records, forwarders)
- SMB file shares (NTFS + share permissions)
- Windows Defender Firewall (rules, profiles)
- Windows Server security hardening
- Python OOP with dataclasses
- PowerShell scripting

---

## Author

Rayan — BUT Réseaux & Télécommunications, IUT de Rouen
