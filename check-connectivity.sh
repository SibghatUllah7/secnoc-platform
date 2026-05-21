#!/bin/bash
while true; do
    if ! ping -c 1 -W 2 192.168.56.254 > /dev/null 2>&1; then
        echo "$(date): Gateway unreachable - adding route"
        sudo ip route add 10.0.0.0/8 via 192.168.56.254 2>/dev/null
    fi
    sleep 30
done
