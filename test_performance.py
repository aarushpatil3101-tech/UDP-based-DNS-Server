import socket
import threading
import struct
import random
import time

server = ("127.0.0.1", 9000)

def build_query(domain):
    tid = random.randint(0, 65535)
    header = struct.pack(">HHHHHH", tid, 0x0100, 1, 0, 0, 0)

    qname = b''
    for part in domain.split('.'):
        qname += bytes([len(part)]) + part.encode()
    qname += b'\x00'

    question = qname + struct.pack(">HH", 1, 1)
    return header + question


def extract_ip(response):
    return ".".join(str(b) for b in response[-4:])


def send_query(i, domain, results):
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    query = build_query(domain)

    start = time.time()
    client.sendto(query, server)
    response, _ = client.recvfrom(512)
    end = time.time()

    elapsed = end - start
    ip = extract_ip(response)

    print(f"Request {i} | Query: {domain} | Response: {ip} | Time: {elapsed:.4f}s")

    results.append(elapsed)


domains = [
    "example.com",   # local
    "test.com",      # local
    "google.com",    # forwarded
    "facebook.com",  # forwarded
    "openai.com"     # forwarded
]
num_requests = 50
results = []
threads = []

print("Starting Performance Test...\n")

start_total = time.time()

for i in range(1, num_requests + 1):
    domain = random.choice(domains)
    t = threading.Thread(target=send_query, args=(i, domain, results))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end_total = time.time()

# Summary
total_time = end_total - start_total
throughput = num_requests / total_time
avg_time = sum(results) / len(results)

print("\n----- PERFORMANCE SUMMARY -----")
print(f"Total Requests       : {num_requests}")
print(f"Total Time           : {total_time:.4f} seconds")
print(f"Average Response Time: {avg_time:.4f} seconds")
print(f"Throughput           : {throughput:.2f} requests/sec")