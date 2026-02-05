import asyncio
import asyncssh
import os
import requests
from dotenv import load_dotenv
from database import init_db, log_attempt

load_dotenv()

HOST = os.getenv("HONEYPOT_HOST", "0.0.0.0")
PORT = int(os.getenv("HONEYPOT_PORT", "2222"))
HOST_KEY = os.getenv("HOST_KEY_PATH", "host_key")

GEO_CACHE: dict[str, dict] = {}


def geoip(ip: str) -> tuple[str, str]:
    if ip in GEO_CACHE:
        cached = GEO_CACHE[ip]
        return cached.get("country", ""), cached.get("city", "")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}?fields=country,city", timeout=3)
        data = r.json()
        GEO_CACHE[ip] = data
        return data.get("country", ""), data.get("city", "")
    except Exception:
        GEO_CACHE[ip] = {}
        return "", ""


class HoneypotServer(asyncssh.SSHServer):
    def connection_made(self, conn):
        self._conn = conn
        self._peer = conn.get_extra_info("peername")
        self._ip = self._peer[0] if self._peer else "unknown"
        self._port = self._peer[1] if self._peer else 0
        print(f"[+] Connection from {self._ip}:{self._port}")

    def connection_lost(self, exc):
        pass

    def password_auth_supported(self):
        return True

    def validate_password(self, username, password):
        country, city = geoip(self._ip)
        log_attempt(self._ip, self._port, username, password, country, city)
        print(f"    Attempt: {username}:{password} from {self._ip} ({country})")
        return False

    def public_key_auth_supported(self):
        return False


async def start_server():
    init_db()
    if not os.path.exists(HOST_KEY):
        key = asyncssh.generate_private_key("ssh-rsa")
        key.write_private_key(HOST_KEY)
        print(f"Generated host key: {HOST_KEY}")

    await asyncssh.create_server(
        HoneypotServer,
        host=HOST,
        port=PORT,
        server_host_keys=[HOST_KEY],
    )
    print(f"SSH honeypot listening on {HOST}:{PORT}")
    await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(start_server())
