#!/usr/bin/env python3
import socket
import json
import struct
import time
from datetime import datetime

NETFLOW_PORT = 2055
OUTPUT_FILE = "/var/log/secnoc/netflow.log"

import os
os.makedirs("/var/log/secnoc", exist_ok=True)

def parse_netflow(data):
    if len(data) < 24:
        return None
    version = struct.unpack('!H', data[0:2])[0]
    count = struct.unpack('!H', data[2:4])[0]
    return {"version": version, "count": count, "timestamp": datetime.utcnow().isoformat()}

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('0.0.0.0', NETFLOW_PORT))
    print(f"NetFlow collector listening on port {NETFLOW_PORT}")
    
    with open(OUTPUT_FILE, 'a') as f:
        while True:
            try:
                data, addr = sock.recvfrom(4096)
                flow = parse_netflow(data)
                if flow:
                    flow['source'] = addr[0]
                    f.write(json.dumps(flow) + '\n')
                    f.flush()
                    print(f"Flow from {addr[0]}: {flow}")
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    main()
