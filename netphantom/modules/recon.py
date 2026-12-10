import socket
import ipaddress
import requests
import dns.resolver
import whois
from urllib.parse import urlparse

class ReconEngine:
    def __init__(self, target):
        self.raw_target = target.strip()
        self.domain = None
        self.ip = None
        self.is_domain = False

    def resolve_target(self):
        cleaned = self.raw_target
        if "://" in cleaned:
            cleaned = urlparse(cleaned).netloc
        cleaned = cleaned.split("/")[0].split(":")[0]

        try:
            ipaddress.ip_address(cleaned)
            self.ip = cleaned
            self.is_domain = False
            return True
        except ValueError:
            try:
                self.ip = socket.gethostbyname(cleaned)
                self.domain = cleaned
                self.is_domain = True
                return True
            except socket.gaierror:
                return False

    def fetch_ip_intel(self):
        if not self.ip:
            return None
        
        fields = "status,message,continent,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,reverse,mobile,proxy,hosting,query"
        url = f"http://ip-api.com{self.ip}?fields={fields}"
        
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            if data.get("status") != "success":
                return None

            ip_obj = ipaddress.ip_address(self.ip)
            ip_type = "IPv6" if ip_obj.version == 6 else "IPv4"
            eu_countries = {
                "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR",
                "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL",
                "PL", "PT", "RO", "SK", "SI", "ES", "SE"
            }
            is_eu = data.get("countryCode") in eu_countries

            return {
                "geolocation": {
                    "status": "success",
                    "target": self.ip,
                    "domain": self.domain,
                    "is_eu": is_eu,
                    "ip_type": ip_type,
                    "city": data.get("city"),
                    "region": data.get("regionName"),
                    "region_code": data.get("region"),
                    "country_name": data.get("country"),
                    "country_code": data.get("countryCode"),
                    "latitude": data.get("lat"),
                    "longitude": data.get("lon"),
                    "zip_code": data.get("zip"),
                    "timezone": data.get("timezone")
                },
                "network": {
                    "asn": data.get("as"),
                    "isp": data.get("isp"),
                    "org": data.get("org"),
                    "reverse_dns": data.get("reverse")
                },
                "security": {
                    "is_mobile": data.get("mobile", False),
                    "is_proxy": data.get("proxy", False),
                    "is_hosting": data.get("hosting", False)
                }
            }
        except Exception:
            return None

    def fetch_dns_whois(self):
        if not self.is_domain or not self.domain:
            return None

        dns_info = {
            "registrar": None,
            "creation_date": None,
            "expiration_date": None,
            "name_servers": [],
            "mx_records": []
        }

        try:
            w = whois.whois(self.domain)
            dns_info["registrar"] = w.registrar
            c_date = w.creation_date[0] if isinstance(w.creation_date, list) else w.creation_date
            e_date = w.expiration_date[0] if isinstance(w.expiration_date, list) else w.expiration_date
            dns_info["creation_date"] = str(c_date).split(" ")[0] if c_date else None
            dns_info["expiration_date"] = str(e_date).split(" ")[0] if e_date else None
        except Exception:
            pass

        try:
            ns_answers = dns.resolver.resolve(self.domain, 'NS')
            dns_info["name_servers"] = [str(rdata.target).rstrip('.') for rdata in ns_answers]
        except Exception:
            pass

        try:
            mx_answers = dns.resolver.resolve(self.domain, 'MX')
            dns_info["mx_records"] = [str(rdata.exchange).rstrip('.') for rdata in mx_answers]
        except Exception:
            pass

        return dns_info
