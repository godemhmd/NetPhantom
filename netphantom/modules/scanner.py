import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from colorama import Fore, Style

class PortScanner:
    COMMON_PORTS = [
        20, 21, 22, 23, 25, 53, 67, 68, 69, 80, 110, 111, 123, 135, 137, 138, 139,
        143, 161, 162, 389, 443, 445, 465, 514, 587, 631, 636, 873, 993, 995,
        1080, 1194, 1433, 1434, 1521, 1723, 2049, 2082, 2083, 2086, 2087, 2095,
        2096, 2181, 2375, 2376, 3000, 3128, 3306, 3389, 4444, 5000, 5432, 5601,
        5900, 5985, 5986, 6379, 7001, 8000, 8008, 8080, 8081, 8443, 8888, 9000,
        9090, 9200, 9300, 10000, 11211, 27017, 27018, 50000
    ]

    def __init__(self, target_ip, full_scan=False, threads=300, timeout=1.0):
        self.target_ip = target_ip
        self.full_scan = full_scan
        self.threads = threads
        self.timeout = timeout
        self.open_ports = []

    def _grab_banner(self, sock, port):
        try:
            sock.settimeout(1.2)
            if port in [80, 443, 8080, 8443]:
                sock.sendall(b"HEAD / HTTP/1.0\r\nHost: target\r\n\r\n")
            banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
            if banner:
                first_line = banner.splitlines()[0]
                return first_line[:65]
        except Exception:
            pass
        
        try:
            return socket.getservbyport(port, "tcp").upper()
        except Exception:
            return None

    def _check_port(self, port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                result = sock.connect_ex((self.target_ip, port))
                if result == 0:
                    banner = self._grab_banner(sock, port)
                    return {"port": port, "service": banner}
        except Exception:
            pass
        return None

    def run(self, show_progress=True):
        ports_to_scan = list(range(1, 65536)) if self.full_scan else self.COMMON_PORTS
        total = len(ports_to_scan)
        completed = 0
        self.open_ports = []

        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = {executor.submit(self._check_port, p): p for p in ports_to_scan}
            for future in as_completed(futures):
                completed += 1
                res = future.result()
                if res:
                    self.open_ports.append(res)
                
                if show_progress and (completed % 250 == 0 or completed == total):
                    percent = (completed / total) * 100
                    sys.stdout.write(
                        f"\r{Fore.CYAN}[*] {percent:5.1f}% ({completed}/{total}) | "
                        f"{Fore.GREEN}Open: {len(self.open_ports)}{Style.RESET_ALL}"
                    )
                    sys.stdout.flush()

        if show_progress:
            print()

        self.open_ports.sort(key=lambda x: x["port"])
        return self.open_ports
