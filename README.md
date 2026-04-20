# Custom DNS Server using UDP

## 📌 Description

This project implements a lightweight DNS server using UDP sockets. The server resolves predefined domain names using a local JSON database and forwards unknown queries to an external DNS server (Google DNS - 8.8.8.8).

---

## 🚀 Features

* UDP-based DNS server
* DNS query parsing (binary packet handling)
* Local domain resolution using JSON database
* Recursive query forwarding
* Multi-client support using threading
* Basic security (input validation)
* Custom DNS client for testing

---

## 🛠 Technologies Used

* Python
* Socket Programming (UDP)
* JSON

---

## ▶️ How to Run

### Step 1: Start Server

```
python dns_server.py
```

### Step 2: Run Client

```
python dns_client.py
```

### Step 3: Enter Domain

Example:

```
example.com
google.com
```

---

## 🧪 Testing

### Local Resolution

```
example.com → 1.2.3.4
```

### Forwarding

```
google.com → resolved via Google DNS
```

---

## ⚡ Performance Testing

Run:

```
python performance_test.py
```

---

## 🔐 Security Considerations

* Input validation (packet size check)
* Prevents invalid DNS packets

---

## 📊 Project Structure

```
DNS_Project/
│
├── dns_server.py
├── dns_client.py
├── domain_db.json
├── performance_test.py
├── README.md
```

---

## 🎯 Conclusion

This project demonstrates a functional DNS server capable of handling multiple clients, resolving local domains, and forwarding queries to external DNS servers.
