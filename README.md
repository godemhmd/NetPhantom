# 👻 NetPhantom (شبح الشبكة) — الإصدار `v2.0.0`

**تطوير:** `godemhmd` | **الرخصة:** `GPL-3.0` | **الإصدار الحالي:** `2.0.0` (مُثبت في ملف `VERSION`)

---

## 🇸🇦 الوصف التفصيلي باللغة العربية

**NetPhantom (شبح الشبكة)** هو إطار عمل استطلاعي (OSINT) مفتوح المصدر مبني بلغة بايثون، صُمم لجمع المعلومات الاستخباراتية الشاملة عن عناوين الشبكة والنطاقات، ومسح كافة المنافذ (1–65535) بدقة عالية.

### المميزات والقدرات التقنية:
1. **الفحص الذكي المزدوج (IP & Domain):** يتعرف تلقائياً على الهدف (عنوان IP أو نطاق أو رابط)، ويستخرج الموقع الجغرافي الدقيق، مزود الخدمة (`ISP`)، رقم النظام المستقل (`ASN`)، النطاق العكسي (`Reverse DNS`)، ويكشف استخدام `VPN` أو `Proxy` أو خوادم الاستضافة.
2. **استخراج سجلات النطاق والملكية (DNS & WHOIS):** يجلب الشركة المسجلة للنطاق، تاريخ الإنشاء والانتهاء، وخوادم الأسماء (`NS`) والبريد (`MX`).
3. **ماسح المنافذ الشامل (1–65535):** يمسح كافة المنافذ المعروفة وغير المعروفة بتعدد خيوط فائق السرعة (`Multi-threading`)، مع **التحقق الفعلي وسحب الهوية (Banner Grabbing)** لضمان عدم وجود نتائج وهمية.
4. **تعريب كامل ومستقل 100% (`--lang ar`):** يحول واجهة الطرفية، القوائم، الحالات (`نعم`/`لا`)، واجهة الويب (`RTL`)، والتقارير المصدرة إلى اللغة العربية الصافية.
5. **واجهة مزدوجة وتصدير تلقائي للتقارير:** يعمل عبر سطر الأوامر (`netphantom-cli`) أو عبر واجهة ويب محلية (`netphantom-web`)، ويحفظ التقارير بصيغ `JSON` و `TXT` و `HTML` داخل مجلد `reports/`.

---

## 📥 أوامر التنزيل والتثبيت (Installation)

### على نظام Kali Linux / Linux:
```bash
git clone https://github.com
cd NetPhantom
pip install -r REQUIREMENTS --break-system-packages
chmod +x netphantom-cli netphantom-web
```

### عبر حاوية Docker:
```bash
docker build -t netphantom .
docker run --rm netphantom -t 8.8.8.8 --lang ar
```

---

## 🚀 أوامر التشغيل المفصّلة (Usage)

* **فحص باللغة العربية الكاملة:**
  ```bash
  ./netphantom-cli -t 8.8.8.8 --lang ar
  ```
* **فحص باللغة الإنجليزية:**
  ```bash
  ./netphantom-cli -t 8.8.8.8 --lang en
  ```
* **فحص نطاق + جميع المنافذ (1–65535) + حفظ تقرير HTML:**
  ```bash
  ./netphantom-cli -t example.com --full-ports --lang ar --format html
  ```
* **فحص قائمة أهداف من ملف نصي:**
  ```bash
  ./netphantom-cli -f targets.txt --format json
  ```
* **تشغيل واجهة الويب في المتصفح (`http://127.0.0.1:5000`):**
  ```bash
  ./netphantom-web
  ```

---

## 🇬🇧 Detailed Description (English)

**NetPhantom** is an open-source, modular OSINT and full-range port reconnaissance framework built in Python by **godemhmd** (Current Release: `v2.0.0`).

* **Dual Intelligence Engine:** Automatically resolves IP addresses and domains, extracting Geolocation, ISP, ASN, Reverse DNS, and Proxy/VPN/Hosting detection.
* **DNS & WHOIS Enumeration:** Queries registrar details, creation/expiration dates, Name Servers (`NS`), and Mail Servers (`MX`).
* **Full-Spectrum Port Scanner (`1–65535`):** High-speed multi-threaded scanning across all TCP ports with active **Banner Grabbing** to eliminate false positives.
* **100% Bilingual Interface (`--lang ar` / `--lang en`):** Seamless switching between English and native Arabic across CLI, RTL Web UI, and reports.
* **Automated Reporting (`--format`):** Exports clean `JSON`, `TXT`, and dark-themed `HTML` reports into the `reports/` directory.

---

### 🔄 الوضع التفاعلي وتبديل اللغة الداخلي (Interactive Mode)
يمكنك تشغيل الأداة مباشرة بدون أي معاملات لفتح القائمة التفاعلية والتبديل الفوري بين العربية والإنجليزية بضغطة زر:
```bash
./netphantom-cli
```
