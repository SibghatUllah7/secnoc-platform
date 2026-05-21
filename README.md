# SecNOC Platform — Secure Network Operations Center

A full-stack enterprise-grade security and network monitoring platform built from scratch, combining offensive security tactics with robust network defense and infrastructure design.

## Architecture
[GNS3 Network] → [Telemetry Pipeline] → [Secu## Stack

| Layer | Technologies |
|---|---|
| Network Simulation | GNS3, MikroTik CHR, OSPF, VLANs, IPSec VPN |
| Telemetry | NetFlow, LibreNMS, Zeek, ELK Stack |
| Security | Wazuh SIEM, Suricata IDS, MITRE ATT&CK |
| Automation | Python, Netmiko, NAPALM |
| Dashboard | Grafana, Docker |

## Features

- Multi-site enterprise network with OSPF routing and IPSec VPN
- Real-time security monitoring with 1000+ alerts processed
- MITRE ATT&CK mapped detections
- Automated threat response — blocks attacker IPs on routers automatically
- Network telemetry via NetFlow and SNMP
- Packet analysis with Zeek
- Unified NOC dashboard in Grafana

## Network Topology

[PC-MGMT]──┐
[PC-USERS]─┤R1-HQ]──OSPF──[R3-ISP]──OSPF──[R2-Branch]──[PC-BRANCH]
[PC-DMZ]───┘    └────────IPSec VPN────────┘
VLANs: 10/20/30

## Setup

### Prerequisites
- VirtualBox
- GNS3 2.2.58
- Ubuntu Server 22.04

### Quick Start
```bash
git clone https://github.com/SibghatUllah7/secnoc-platform
cd secnoc-platform
docker compose up -d
```

## Screenshots

### GNS3 Network Topology
![GNS3 Topology](docs/screenshots/gns3-topology.png)

### Wazuh Security Dashboard
![Wazuh Dashboard](docs/screenshots/wazuh-dashboard.png)

### Grafana NOC Dashboard
![Grafana Dashboard](docs/screenshots/grafana-dashboard.png)

### Automated Response
![Auto Response](docs/screenshots/auto-response.png)

## Skills Demonstrated

- Enterprise network design and configuration
- OSPF, BGP, VLANs, IPSec VPN
- SIEM deployment and rule writing
- Intrusion detection with Suricata
- Network automation with Python/Netmiko
- Security monitoring and incident response
- Docker containerization
- Linux system administration

## Author

Sibghat Ullah — Final Year ECE Student, UET Peshawar
- GitHub: github.com/SibghatUllah7
- Email: sibghatkhan976@gmail.com
- LinkedIn: linkedin.com/in/sibghat-ullah-493a73323
