import socket
import json
import threading

server_ip = "0.0.0.0"
server_port = 9050

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((server_ip, server_port))

print("DNS Server running on port", server_port)

# Load domain records
with open("domain_db.json") as f:
    dns_records = json.load(f)


def parse_domain(data):
    try:
        domain = ''
        i = 12
        length = data[i]

        while length != 0:
            i += 1
            domain += data[i:i+length].decode(errors='ignore') + '.'
            i += length
            length = data[i]

        return domain[:-1]
    except:
        return ""


def build_response(data, ip):
    transaction_id = data[:2]
    flags = b'\x81\x80'  # standard DNS response
    counts = b'\x00\x01\x00\x01\x00\x00\x00\x00'

    header = transaction_id + flags + counts
    question = data[12:]

    answer = b'\xc0\x0c'  # pointer to domain name
    answer += b'\x00\x01\x00\x01\x00\x00\x00\x3c\x00\x04'
    answer += socket.inet_aton(ip)

    return header + question + answer


def forward_query(data):
    google_dns = ("8.8.8.8", 53)
    temp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    temp_sock.settimeout(5)

    try:
        temp_sock.sendto(data, google_dns)
        response, _ = temp_sock.recvfrom(512)
        return response
    except Exception as e:
        print("Forwarding failed:", e)
        return None
    finally:
        temp_sock.close()


def handle_client(data, addr):
    try:
        client_ip, client_port = addr

        # Log raw packet source
        print(f"\nRAW DATA RECEIVED from IP: {client_ip}, Port: {client_port}")

        # Basic security check
        if len(data) > 512:
            print(f"Invalid packet dropped from {client_ip}")
            return

        domain = parse_domain(data)

        if not domain:
            print(f"Invalid domain request from {client_ip}")
            return

        # Log query clearly
        print(f"Client IP: {client_ip}")
        print(f"Requested Domain: {domain}")

        # Resolve domain
        if domain in dns_records:
            print("Resolved locally")
            response = build_response(data, dns_records[domain])
        else:
            print("Forwarding to Google DNS")
            response = forward_query(data)

        if response:
            sock.sendto(response, addr)
            print(f"Response sent to {client_ip}")

    except Exception as e:
        print("Error handling request:", e)


while True:
    data, addr = sock.recvfrom(512)
    threading.Thread(target=handle_client, args=(data, addr)).start()