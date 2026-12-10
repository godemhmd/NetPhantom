<div align="center">

# 👻 NetPhantom (شبح الشبكة)

**Comprehensive OSINT, DNS/WHOIS & Full-Range Port Reconnaissance Framework**  
**إطار عمل متكامل للاستطلاع المفتوح وفحص النطاقات وجميع المنافذ (1–65535)**

[![Version](https://shields.io)](VERSION)
[![Python](https://shields.io)](https://python.org)
[![License](https://shields.io)](LICENSE)
[![Platform](https://shields.io)](#)

**Developed by [godemhmd](https://github.com)**

</div>

---

## 📖 Overview | نظرة عامة

**NetPhantom** is a modular, fast, and bilingual reconnaissance framework inspired by Recon-ng. It is engineered for penetration testers and security researchers to gather deep intelligence on IP addresses and domains, enumerate all 65,535 TCP ports with live banner verification, and export structured reports.

**NetPhantom (شبح الشبكة)** هو إطار عمل استطلاعي معياري وسريع ثنائي اللغة، صُمم لتمكين مختبري الاختراق والباحثين الأمنيين من جمع معلومات استخباراتية شاملة حول عناوين الشبكة والنطاقات، ومسح كافة المنافذ (1–65535) مع التحقق الفعلي من الخدمات النشطة، وتصدير تقارير احترافية.

---

## ✨ Key Features | المميزات الرئيسية

* 🌐 **Dual Intelligence Engine (IP & Domain):** Automatically resolves domains to IPs and extracts Geolocation, ASN, ISP, Reverse DNS, Threat/Proxy status, plus full **DNS (NS/MX)** and **WHOIS** records.
* 🔍 **Full-Spectrum Port Scanner (1–65535):** Multi-threaded scanning covering both well-known and ephemeral/unknown ports with active **Banner Grabbing** to eliminate false positives.
* 🌍 **100% Full Localization (`--lang ar` / `--lang en`):** Seamless switching between English and complete, native Arabic interface (including RTL Web UI and reports).
* 🖥️ **Dual Interface (CLI & Web UI):** Fast terminal execution (`netphantom-cli`) alongside an integrated Flask web dashboard (`netphantom-web`).
* 📂 **Automated Reporting (`--format`):** Export clean reports in `JSON`, `TXT`, or dark-themed `HTML` directly into the `reports/` directory.
* 📦 **Batch Scanning (`-f`):** Scan lists of multiple targets from a text file in a single run.

---

## 🚀 Installation | التثبيت

### Kali Linux / Standard Linux
```bash
git clone https://github.com
cd NetPhantom
pip install -r REQUIREMENTS --break-system-packages
chmod +x netphantom-cli netphantom-web
```

### Docker
```bash
docker build -t netphantom .
docker run --rm netphantom -t 8.8.8.8
```

---

## 🛠️ Usage Examples | أمثلة الاستخدام

**1. Standard IP Reconnaissance (English):**
```bash
./netphantom-cli -t 8.8.8.8
```

**2. Full 100% Arabic Interface (واجهة عربية بالكامل):**
```bash
./netphantom-cli -t 8.8.8.8 --lang ar
```

**3. Deep Domain Scan + All 65,535 Ports + HTML Report:**
```bash
./netphantom-cli -t example.com --full-ports --format html --lang ar
```

**4. Bulk Scan from File:**
```bash
./netphantom-cli -f targets.txt --format json
```

**5. Launch Web Interface (واجهة الويب):**
```bash
./netphantom-web --host 127.0.0.1 --port 5000
```

---

## ⚠️ Legal Disclaimer | إخلاء المسؤولية

This tool is developed by **godemhmd** strictly for educational purposes, authorized security assessments, and legitimate network diagnostics. Unauthorized scanning of networks or systems without explicit permission is illegal. The developer assumes no liability for misuse.

تم تطوير هذه الأداة من قِبل **godemhmd** للأغراض التعليمية والفحوصات الأمنية المصرح بها فقط. يتحمل المستخدم المسؤولية القانونية الكاملة عن أي استخدام غير مصرح به.
