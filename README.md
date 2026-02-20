# SSH Honeypot

A fake SSH server that captures and analyzes brute-force login attempts in real time.

## Stack

- **Honeypot** — Python, asyncssh (fake SSH server on port 2222)
- **API** — FastAPI, SQLite
- **Dashboard** — React, Vite
- **Container** — Docker, docker-compose

## How it works

1. The honeypot listens on port 2222 and mimics a real SSH server
2. Every authentication attempt is rejected and logged (IP, username, password, timestamp)
3. GeoIP lookup enriches each record with country and city
4. The React dashboard displays live stats with auto-refresh every 10s

## Features

- Real-time attack feed (last 50 attempts)
- Top usernames, passwords, IPs, countries
- Attempts by hour chart
- Live indicator auto-refreshing

## Getting started

```bash
docker-compose up --build
```

- Dashboard: `http://localhost`
- Honeypot: port `2222`
- API: `http://localhost:8001/docs`

> Run on a public server to capture real attack traffic. Never use port 22 for the honeypot on a production machine.

## Example data

Typical credentials attackers try:
- `root:root`, `root:123456`, `admin:admin`, `ubuntu:ubuntu`
- Most attacks come from botnets targeting default credentials
