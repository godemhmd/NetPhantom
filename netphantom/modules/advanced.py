import socket
import ssl
import subprocess
import requests
import dns.resolver

class AdvancedTools:
    COMMON_SUBDOMAINS = [
        "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1", "webdisk",
        "ns2", "cpanel", "whm", "autodiscover", "autoconfig", "m", "imap", "test",
        "ns", "blog", "pop3", "dev", "www2", "admin", "forum", "news", "vpn", "ns3",
        "mail2", "new", "mysql", "old", "lists", "support", "mobile", "mx", "static",
        "docs", "beta", "shop", "sql", "secure", "demo", "cp", "calendar", "wiki",
        "web", "media", "email", "images", "img", "www1", "intranet", "portal", "video",
        "sip", "dns2", "api", "cdn", "stats", "dns1", "ns4", "www3", "dns", "search",
        "staging", "server", "mx1", "chat", "wap", "my", "svn", "mail1", "sites",
        "proxy", "ads", "host", "crm", "cms", "backup", "mx2", "lyncdiscover", "info",
        "apps", "download", "remote", "db", "forums", "store", "relay", "files", "app"
    ]

    @staticmethod
    def get_all_dns(domain):
        records = {}
        for rtype in ["A", "AAAA", "CNAME", "MX", "NS", "TXT"]:
            try:
                answers = dns.resolver.resolve(domain, rtype)
                records[rtype] = [str(r).rstrip(".") for r in answers]
            except Exception:
                records[rtype] = []
        return records

    @staticmethod
    def analyze_http_headers(domain):
        url = domain if domain.startswith("http") else f"http://{domain}"
        try:
            resp = requests.get(url, timeout=8, allow_redirects=True)
            sec_headers = [
                "Strict-Transport-Security", "Content-Security-Policy",
                "X-Frame-Options", "X-Content-Type-Options",
                "X-XSS-Protection", "Referrer-Policy", "Server", "X-Powered-By"
            ]
            found = {h: resp.headers.get(h) for h in sec_headers if resp.headers.get(h)}
            found["Status_Code"] = resp.status_code
            found["Final_URL"] = resp.url
            return found
        except Exception:
            return None

    @staticmethod
    def inspect_ssl(domain):
        clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
        ctx = ssl.create_default_context()
        try:
            with socket.create_connection((clean_domain, 443), timeout=6) as sock:
                with ctx.wrap_socket(sock, server_hostname=clean_domain) as ssock:
                    cert = ssock.getpeercert()
                    issuer = dict(x[0] for x in cert.get("issuer", []))
                    subject = dict(x[0] for x in cert.get("subject", []))
                    return {
                        "Common_Name": subject.get("commonName"),
                        "Issuer": issuer.get("organizationName") or issuer.get("commonName"),
                        "Valid_From": cert.get("notBefore"),
                        "Valid_Until": cert.get("notAfter"),
                        "TLS_Version": ssock.version()
                    }
        except Exception:
            return None

    @classmethod
    def find_subdomains(cls, domain):
        clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
        discovered = []
        for sub in cls.COMMON_SUBDOMAINS:
            fqdn = f"{sub}.{clean_domain}"
            try:
                ip = socket.gethostbyname(fqdn)
                discovered.append({"subdomain": fqdn, "ip": ip})
            except Exception:
                pass
        return discovered

    @staticmethod
    def check_ping(target):
        try:
            res = subprocess.run(["ping", "-c", "3", "-W", "2", target], capture_output=True, text=True)
            return res.stdout if res.returncode == 0 else None
        except Exception:
            return None
