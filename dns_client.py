import socket
import struct
import random
import re

server = ("10.216.182.66", 9000)

def build_query(domain):
    tid = random.randint(0, 65535)
    header = struct.pack(">HHHHHH", tid, 0x0100, 1, 0, 0, 0)

    qname = b''
    for part in domain.split('.'):
        qname += bytes([len(part)]) + part.encode()
    qname += b'\x00'

    question = qname + struct.pack(">HH", 1, 1)
    return header + question


sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

domain = input("Enter domain: ")
#input validation
if not re.match(r"^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", domain):
    print("Invalid domain format")
    exit()

query = build_query(domain)

sock.sendto(query, server)

response, _ = sock.recvfrom(512)

# Extract IP from last 4 bytes
ip = ".".join(str(b) for b in response[-4:])

print("Resolved IP Address:", ip)