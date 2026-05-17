import nmap

scanner = nmap.PortScanner()

target = input("Enter Target IP or Website: ")

print("\nScanning Target...\n")

scanner.scan(target, '1-100')

for host in scanner.all_hosts():

    print(f"Host: {host}")

    for proto in scanner[host].all_protocols():

        ports = scanner[host][proto].keys()

        for port in ports:
            print(f"[OPEN] Port {port}")

print("\nScan Completed Successfully.")