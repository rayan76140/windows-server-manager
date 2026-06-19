#!/usr/bin/env python3
"""
WindowsServerManager - Main CLI
Generate PowerShell scripts for Windows Server administration.

Usage:
  python main.py --generate    # Generate all PowerShell scripts
  python main.py --audit       # Generate security audit script
  python main.py --all         # Generate everything
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from core.models import (
    ServerInfo, ADConfig, ADUser, ADGroup, ADOU,
    DHCPConfig, DHCPReservation, DNSConfig,
    ShareConfig, FirewallRule, WindowsProfile
)
from generators.ad_generator       import save_ad_scripts
from generators.dhcp_generator     import save_dhcp_script
from generators.dns_generator      import save_dns_script
from generators.shares_generator   import save_shares_script
from generators.firewall_generator import save_firewall_script
from audit.auditor                 import save_audit_script


def build_sample_profile() -> WindowsProfile:
    info = ServerInfo(
        hostname="SRV-DC01",
        ip="192.168.1.10",
        domain="lab.local",
        netbios_name="LAB",
        admin="Administrator",
        description="Primary Domain Controller — IUT de Rouen",
        os="Windows Server 2022"
    )

    ad = ADConfig(
        domain_name="lab.local",
        netbios_domain="LAB",
        safe_mode_password="P@ssw0rd2024!",
        ous=[
            ADOU("Users",   "DC=lab,DC=local", "Utilisateurs du domaine"),
            ADOU("Groups",  "DC=lab,DC=local", "Groupes de sécurité"),
            ADOU("Computers","DC=lab,DC=local","Postes clients"),
            ADOU("Servers", "DC=lab,DC=local", "Serveurs"),
        ],
        users=[
            ADUser("jdupont",   "Jean",   "Dupont",   "P@ssw0rd!", "OU=Users,DC=lab,DC=local",  "jdupont@lab.local",   "Réseau"),
            ADUser("mmartin",   "Marie",  "Martin",   "P@ssw0rd!", "OU=Users,DC=lab,DC=local",  "mmartin@lab.local",   "Systèmes"),
            ADUser("tleblanc",  "Thomas", "Leblanc",  "P@ssw0rd!", "OU=Users,DC=lab,DC=local",  "tleblanc@lab.local",  "Développement"),
            ADUser("sysadmin",  "Sys",    "Admin",    "Adm1n@Lab!", "OU=Users,DC=lab,DC=local", "sysadmin@lab.local",  "IT"),
        ],
        groups=[
            ADGroup("GRP-Reseau",  "Global", "Security", "Equipe réseau",  ["jdupont"],            "OU=Groups,DC=lab,DC=local"),
            ADGroup("GRP-Systemes","Global", "Security", "Equipe systèmes",["mmartin","sysadmin"], "OU=Groups,DC=lab,DC=local"),
            ADGroup("GRP-Dev",     "Global", "Security", "Développeurs",   ["tleblanc"],           "OU=Groups,DC=lab,DC=local"),
        ]
    )

    dhcp = DHCPConfig(
        scope_name="LAN Lab IUT",
        scope_id="192.168.1.0",
        subnet_mask="255.255.255.0",
        range_start="192.168.1.100",
        range_end="192.168.1.200",
        gateway="192.168.1.1",
        dns_servers=["192.168.1.10"],
        lease_days=8,
        domain_name="lab.local",
        exclusions=[("192.168.1.1", "192.168.1.20")],
        reservations=[
            DHCPReservation("PC-Admin", "192.168.1.50", "AA-BB-CC-DD-EE-FF", "Poste administrateur"),
            DHCPReservation("Printer01","192.168.1.51", "11-22-33-44-55-66", "Imprimante réseau"),
        ]
    )

    dns = DNSConfig(
        zone_name="lab.local",
        a_records={
            "SRV-DC01":   "192.168.1.10",
            "SRV-FILE01": "192.168.1.11",
            "gateway":    "192.168.1.1",
        },
        cname_records={
            "dc":   "SRV-DC01.lab.local",
            "files":"SRV-FILE01.lab.local",
        },
        ptr_zone="1.168.192.in-addr.arpa"
    )

    shares = [
        ShareConfig("Commun",     "D:\\Partages\\Commun",    "Dossier commun",
                    full_access=["LAB\\GRP-Reseau","LAB\\GRP-Systemes"],
                    read_access=["LAB\\GRP-Dev"]),
        ShareConfig("Logiciels",  "D:\\Partages\\Logiciels", "Dépôt logiciels",
                    read_access=["LAB\\Domain Users"],
                    full_access=["LAB\\GRP-Systemes"]),
        ShareConfig("Sysadmin",   "D:\\Partages\\Sysadmin",  "Dossier admins uniquement",
                    full_access=["LAB\\GRP-Systemes"]),
    ]

    firewall_rules = [
        FirewallRule("Allow RDP Domain",       "Inbound", "TCP",  "3389", "Allow", "Domain"),
        FirewallRule("Allow SMB Domain",        "Inbound", "TCP",  "445",  "Allow", "Domain"),
        FirewallRule("Allow DNS",               "Inbound", "UDP",  "53",   "Allow", "Domain,Private"),
        FirewallRule("Allow DHCP Server",       "Inbound", "UDP",  "67",   "Allow", "Domain,Private"),
        FirewallRule("Allow LDAP",              "Inbound", "TCP",  "389",  "Allow", "Domain"),
        FirewallRule("Allow LDAPS",             "Inbound", "TCP",  "636",  "Allow", "Domain"),
        FirewallRule("Allow Kerberos TCP",      "Inbound", "TCP",  "88",   "Allow", "Domain"),
        FirewallRule("Allow Kerberos UDP",      "Inbound", "UDP",  "88",   "Allow", "Domain"),
        FirewallRule("Allow ICMP",              "Inbound", "ICMPv4","Any", "Allow", "Domain,Private"),
        FirewallRule("Block Telnet",            "Inbound", "TCP",  "23",   "Block", "Any"),
        FirewallRule("Block FTP",               "Inbound", "TCP",  "21",   "Block", "Any"),
    ]

    return WindowsProfile(
        info=info, ad=ad, dhcp=dhcp,
        dns=dns, shares=shares, firewall_rules=firewall_rules
    )


def run_generate(output_dir: str = "output") -> list[str]:
    profile = build_sample_profile()
    info    = profile.info
    files   = []

    print(f"\n[*] Generating PowerShell scripts for {info.hostname} ({info.domain})\n")

    if profile.ad:
        files += save_ad_scripts(info, profile.ad, output_dir)
    if profile.dhcp:
        files.append(save_dhcp_script(info, profile.dhcp, output_dir))
    if profile.dns:
        files.append(save_dns_script(info, profile.dns, output_dir))
    if profile.shares:
        files.append(save_shares_script(info, profile.shares, output_dir))
    if profile.firewall_rules:
        files.append(save_firewall_script(info, profile.firewall_rules, output_dir))

    print(f"\n[✔] {len(files)} scripts generated in '{output_dir}/'")
    return files


def run_audit(output_dir: str = "output"):
    profile = build_sample_profile()
    print(f"\n[*] Generating security audit script for {profile.info.hostname}...\n")
    path = save_audit_script(profile.info, output_dir)
    print(f"\n[✔] Audit script ready — run on Windows Server:\n    powershell -ExecutionPolicy Bypass -File {os.path.basename(path)}\n")


def main():
    parser = argparse.ArgumentParser(
        description="WindowsServerManager — PowerShell generator for BUT RT",
        epilog=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--generate", action="store_true", help="Generate all PS1 config scripts")
    parser.add_argument("--audit",    action="store_true", help="Generate security audit script")
    parser.add_argument("--all",      action="store_true", help="Generate everything")
    parser.add_argument("--output",   default="output",    help="Output directory (default: output)")
    args = parser.parse_args()

    if not any([args.generate, args.audit, args.all]):
        parser.print_help()
        return

    if args.generate or args.all:
        run_generate(args.output)
    if args.audit or args.all:
        run_audit(args.output)

    print("[✔] Done.\n")


if __name__ == "__main__":
    main()
