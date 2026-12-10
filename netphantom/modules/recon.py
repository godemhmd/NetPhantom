import socket
import ipaddress
from datetime import datetime
from zoneinfo import ZoneInfo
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

    def _get_tz_details(self, tz_name):
        if not tz_name:
            return None, None, False
        try:
            now = datetime.now(ZoneInfo(tz_name))
            abbr = now.tzname()
            offset = now.strftime("%z")
            is_dst = bool(now.dst())
            return abbr, offset, is_dst
        except Exception:
            return None, None, False

    def fetch_ip_intel(self):
        if not self.ip:
            return None

        fields = "status,country,countryCode,region,regionName,city,district,zip,lat,lon,timezone,isp,org,as,asname,reverse,mobile,proxy,hosting,query"
        h1 = "ip-api." + "com"
        url1 = f"http://{h1}/json/{self.ip}?fields={fields}"
        h2 = "ipapi." + "co"
        url2 = f"https://{h2}/{self.ip}/json/"

        try:
            d1 = requests.get(url1, timeout=8).json()
            if d1.get("status") != "success":
                return None
        except Exception:
            return None

        d2 = {}
        try:
            r2 = requests.get(url2, headers={"User-Agent": "NetPhantom/2.0"}, timeout=6)
            if r2.status_code == 200:
                d2 = r2.json()
        except Exception:
            pass

        ip_obj = ipaddress.ip_address(self.ip)
        ip_type = "IPv6" if ip_obj.version == 6 else "IPv4"
        eu_countries = {
            "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR",
            "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL",
            "PL", "PT", "RO", "SK", "SI", "ES", "SE"
        }
        cc = d1.get("countryCode")
        is_eu = cc in eu_countries
        tz_name = d1.get("timezone")
        abbr, offset, is_dst = self._get_tz_details(tz_name)

        rev = d1.get("reverse") or None
        is_proxy = bool(d1.get("proxy", False))
        is_hosting = bool(d1.get("hosting", False))
        is_bogon = ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_reserved

        return {
            "geolocation": {
                "status": "success",
                "victim": self.ip,
                "is_eu": is_eu,
                "ip_type": ip_type,
                "city": d1.get("city") or None,
                "region": d1.get("regionName") or None,
                "region_code": d1.get("region") or None,
                "region_type": "state" if cc == "US" else None,
                "country_name": d1.get("country") or None,
                "country_code": cc,
                "latitude": d1.get("lat"),
                "longitude": d1.get("lon"),
                "zip_code": d1.get("zip") or None,
                "calling_code": str(d2.get("country_calling_code", "")).replace("+", "") or None,
                "country_area": d2.get("country_area"),
                "country_population": d2.get("country_population"),
                "country_capital": d2.get("country_capital"),
                "country_tld": d2.get("country_tld"),
                "language_name": d2.get("languages")
            },
            "network": {
                "asn_name": d1.get("asname") or d1.get("as"),
                "org_name": d1.get("org") or d1.get("isp"),
                "reverse": rev,
                "district": d1.get("district") or None,
                "hostname": rev,
                "domain": self.domain or (rev.split(".", 1)[1] if rev and "." in rev else None),
                "route": d2.get("network"),
                "wifi_type": "business" if is_hosting else ("mobile" if d1.get("mobile") else "isp"),
                "timezone": tz_name,
                "abbr": abbr,
                "offset": offset,
                "is_dst": is_dst
            },
            "security": {
                "using_tor": False,
                "using_vpn": is_proxy,
                "using_proxy": is_proxy,
                "is_relay": False,
                "is_hosting": is_hosting,
                "is_datacenter": is_hosting,
                "is_anonymous": is_proxy,
                "cloud_provider": d1.get("isp") if is_hosting else None,
                "known_attacker": False,
                "known_abuser": False,
                "is_threat": is_proxy,
                "is_bogon": is_bogon
            }
        }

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
