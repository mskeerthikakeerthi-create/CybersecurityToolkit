import socket

print("=" * 50)
print("      CYBER SECURITY PORT SCANNER")
print("=" * 50)

target = input("Enter Website or IP Address: ")

ports = [21, 22, 23, 25, 53, 80, 443]

print(f"\nScanning Target: {target}")
print("-" * 40)

for port in ports:

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    socket.setdefaulttimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")
    else:
        print(f"[CLOSED] Port {port}")

    sock.close()

print("\nScan Completed Successfully.")