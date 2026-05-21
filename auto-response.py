#!/usr/bin/env python3
from netmiko import ConnectHandler
import sys
import json
import datetime
import time

ROUTERS = [
    {
        'device_type': 'mikrotik_routeros',
        'host': '10.0.12.1',
        'username': 'admin',
        'password': 'admin@123',
        'port': 22,
        'global_delay_factor': 2,
        'conn_timeout': 20,
        'auth_timeout': 20,
    },
    {
        'device_type': 'mikrotik_routeros',
        'host': '10.0.23.1',
        'username': 'admin',
        'password': 'admin@123',
        'port': 22,
        'global_delay_factor': 2,
        'conn_timeout': 20,
        'auth_timeout': 20,
    }
]

LOG_FILE = "/var/log/secnoc/auto-response.log"

def log(msg):
    timestamp = datetime.datetime.now().isoformat()
    with open(LOG_FILE, 'a') as f:
        f.write(f"{timestamp} - {msg}\n")
    print(f"{timestamp} - {msg}")
def block_ip(attacker_ip):
    log(f"Blocking attacker IP: {attacker_ip}")
    for router in ROUTERS:
        for attempt in range(3):  # retry 3 times
            try:
                log(f"Connecting to {router['host']} attempt {attempt+1}...")
                conn = ConnectHandler(**router)
                cmd = f"/ip firewall filter add chain=input src-address={attacker_ip} action=drop comment=AUTO-BLOCKED"
                conn.send_command_timing(cmd, delay_factor=2)
                log(f"Router {router['host']}: Rule added successfully")
                conn.disconnect()
                break  # success, stop retrying
            except Exception as e:
                log(f"Attempt {attempt+1} failed for {router['host']}: {e}")
                time.sleep(5)  # wait before retry

def unblock_ip(attacker_ip):
    log(f"Unblocking IP: {attacker_ip}")
    for router in ROUTERS:
        try:
            conn = ConnectHandler(**router)
            cmd = f"/ip firewall filter remove [find src-address={attacker_ip}]"
            conn.send_command_timing(cmd, delay_factor=2)
            log(f"Router {router['host']}: Rule removed")
            conn.disconnect()
        except Exception as e:
            log(f"Error: {e}")

def quarantine_vlan(host_ip):
    log(f"Quarantining host: {host_ip}")
    try:
        conn = ConnectHandler(**ROUTERS[0])
        cmd = f"/ip firewall filter add chain=forward src-address={host_ip} action=drop comment=QUARANTINE"
        conn.send_command_timing(cmd, delay_factor=2)
        log(f"Host {host_ip} quarantined successfully")
        conn.disconnect()
    except Exception as e:
        log(f"Error quarantining host: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: auto-response.py [block|unblock|quarantine] [IP]")
        sys.exit(1)
    
    action = sys.argv[1]
    ip = sys.argv[2]
    
    if action == "block":
        block_ip(ip)
    elif action == "unblock":
        unblock_ip(ip)
    elif action == "quarantine":
        quarantine_vlan(ip)
    else:
        print(f"Unknown action: {action}")
