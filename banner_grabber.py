import socket

target = input("Enter Target IP or Website: ")
port = int(input("Enter Port Number: "))

sock = socket.socket()
sock.settimeout(3)

try:
    sock.connect((target, port))

    banner = sock.recv(1024)

    print("\n[+] Banner Information:")
    print(banner.decode())

except:
    print("Banner not found or connection failed.")

sock.close()