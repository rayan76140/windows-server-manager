#!/usr/bin/env python3
"""
WindowsServerManager - Data Models
Dataclasses representing Windows Server service configurations.
"""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class ServerInfo:
    hostname: str
    ip: str
    domain: str
    netbios_name: str
    admin: str = "Administrator"
    description: str = ""
    os: str = "Windows Server 2022"


@dataclass
class ADConfig:
    domain_name: str        = "lab.local"
    netbios_domain: str     = "LAB"
    safe_mode_password: str = "P@ssw0rd2024!"
    forest_level: int       = 7
    domain_level: int       = 7
    install_dns: bool       = True
    users: list             = field(default_factory=list)
    groups: list            = field(default_factory=list)
    ous: list               = field(default_factory=list)


@dataclass
class ADUser:
    username: str
    first_name: str
    last_name: str
    password: str
    ou: str = "OU=Users,DC=lab,DC=local"
    email: str = ""
    department: str = ""
    enabled: bool = True


@dataclass
class ADGroup:
    name: str
    scope: str = "Global"
    category: str = "Security"
    description: str = ""
    members: list = field(default_factory=list)
    ou: str = "OU=Groups,DC=lab,DC=local"


@dataclass
class ADOU:
    name: str
    path: str = "DC=lab,DC=local"
    description: str = ""


@dataclass
class DHCPConfig:
    scope_name: str       = "LAN Scope"
    scope_id: str         = "192.168.1.0"
    subnet_mask: str      = "255.255.255.0"
    range_start: str      = "192.168.1.100"
    range_end: str        = "192.168.1.200"
    gateway: str          = "192.168.1.1"
    dns_servers: list     = field(default_factory=lambda: ["192.168.1.10"])
    lease_days: int       = 8
    domain_name: str      = "lab.local"
    exclusions: list      = field(default_factory=list)
    reservations: list    = field(default_factory=list)


@dataclass
class DHCPReservation:
    name: str
    ip: str
    mac: str
    description: str = ""


@dataclass
class DNSConfig:
    zone_name: str    = "lab.local"
    zone_type: str    = "Primary"
    a_records: dict   = field(default_factory=dict)
    cname_records: dict = field(default_factory=dict)
    ptr_zone: str     = "1.168.192.in-addr.arpa"


@dataclass
class ShareConfig:
    name: str
    path: str
    description: str    = ""
    full_access: list   = field(default_factory=list)
    read_access: list   = field(default_factory=list)
    change_access: list = field(default_factory=list)


@dataclass
class FirewallRule:
    display_name: str
    direction: str    = "Inbound"
    protocol: str     = "TCP"
    local_port: str   = "80"
    action: str       = "Allow"
    profile: str      = "Domain,Private"
    enabled: bool     = True


@dataclass
class WindowsProfile:
    info: ServerInfo
    ad: Optional[ADConfig]      = None
    dhcp: Optional[DHCPConfig]  = None
    dns: Optional[DNSConfig]    = None
    shares: list                = field(default_factory=list)
    firewall_rules: list        = field(default_factory=list)
    created_at: str             = field(default_factory=lambda: datetime.now().isoformat())
