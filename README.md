# 👻 NetPhantom (شبح الشبكة)

**Developed by [godemhmd](https://github.com)** | **License:** GPL-3.0 | **Version:** 1.0.0

## 📖 Overview | نظرة عامة
**NetPhantom** is a modular OSINT & Full-Spectrum Port Reconnaissance Framework (1–65535) with CLI/Web UI and 100% English/Arabic localization.  
**شبح الشبكة (NetPhantom)** هو إطار عمل استطلاعي معياري بلغة بايثون لفحص عناوين الشبكة والنطاقات وجميع المنافذ (1–65535) مع تعريب كامل للواجهة والتقارير.

## ✨ Capabilities | القدرات التقنية
* **Dual Intelligence Engine:** Resolves IPs and domains, extracting Geolocation, ASN, ISP, Reverse DNS, and Proxy/VPN/Hosting status.
* **DNS & WHOIS Enumeration:** Queries registrar details, creation/expiration dates, NS, and MX records.
* **Full Port Scanner (1–65535):** High-speed multi-threaded scanning with active Banner Grabbing to eliminate false positives.
* **100% Bilingual (`--lang ar` / `--lang en`):** Complete switch between English and pure Arabic (CLI, RTL Web UI, and reports).
* **Automated Reports (`--format`):** Exports structured `JSON`, `TXT`, and dark-themed `HTML` reports into `reports/`.

## 🛠️ Quick Usage | التشغيل السريع
```bash
# English Scan
./netphantom-cli -t 8.8.8.8

# Full 100% Arabic Scan + All 65,535 Ports + HTML Report
./netphantom-cli -t example.com --full-ports --lang ar --format html

# Launch Web Dashboard (http://127.0.0.1:5000)
./netphantom-web
```
