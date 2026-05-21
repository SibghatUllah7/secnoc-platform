from netmiko import ConnectHandler

router = {
    'device_type': 'mikrotik_routeros',
    'host': '10.0.12.1',
    'username': 'admin',
    'password': 'admin@123',
    'port': 22,
    'global_delay_factor': 2,
}

print("Connecting to R1-HQ...")
try:
    connection = ConnectHandler(**router)
    print("Connected successfully!")
    output = connection.send_command('/ip address print')
    print(output)
    connection.disconnect()
    print("Done!")
except Exception as e:
    print(f"Error: {e}")
