import os
import json
from datetime import datetime

class ReportExporter:
    def __init__(self, lang_manager):
        self.lang = lang_manager
        self.base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        self.reports_dir = os.path.join(self.base_dir, "reports")
        os.makedirs(self.reports_dir, exist_ok=True)

    def _resolve_filepath(self, target, fmt, custom_path=None):
        if custom_path:
            os.makedirs(os.path.dirname(os.path.abspath(custom_path)), exist_ok=True)
            return custom_path
        
        safe_target = target.replace(":", "_").replace("/", "_")
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{safe_target}_{timestamp}_{self.lang.lang_code}.{fmt}"
        return os.path.join(self.reports_dir, filename)

    def export(self, target, scan_data, fmt="json", custom_path=None):
        fmt = fmt.lower()
        filepath = self._resolve_filepath(target, fmt, custom_path)

        if fmt == "json":
            self._export_json(filepath, scan_data)
        elif fmt == "txt":
            self._export_txt(filepath, scan_data)
        elif fmt == "html":
            self._export_html(filepath, scan_data)
        else:
            raise ValueError("Unsupported format")

        return filepath

    def _export_json(self, filepath, data):
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def _export_txt(self, filepath, data):
        lines = [
            "====================================================",
            f"NETPHANTOM - {self.lang.get('dev_label', raw=True)}: godemhmd",
            "====================================================\n"
        ]

        sections = [
            ("sec_geolocation", data.get("geolocation", {})),
            ("sec_network", data.get("network", {})),
            ("sec_security", data.get("security", {})),
            ("sec_dns", data.get("dns_whois") or {})
        ]

        for sec_key, sec_dict in sections:
            if not sec_dict:
                continue
            lines.append(f"[{self.lang.get(sec_key, raw=True)}]")
            for k, v in sec_dict.items():
                label = self.lang.get(k, raw=True)
                val = ", ".join(v) if isinstance(v, list) else self.lang.translate_value(v, raw=True)
                lines.append(f"  + {label}: {val}")
            lines.append("")

        ports = data.get("ports", [])
        lines.append(f"[{self.lang.get('sec_ports', raw=True)}]")
        if ports:
            for p in ports:
                svc = p["service"] if p["service"] else self.lang.get("val_unknown", raw=True)
                lines.append(f"  + {p['port']}/TCP -> {svc}")
        else:
            lines.append(f"  - {self.lang.get('no_open_ports', raw=True)}")

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    def _export_html(self, filepath, data):
        is_ar = self.lang.lang_code == "ar"
        direction = "rtl" if is_ar else "ltr"
        align = "right" if is_ar else "left"

        def build_rows(sec_dict):
            if not sec_dict:
                return ""
            rows_html = ""
            for k, v in sec_dict.items():
                label = self.lang.get(k, raw=True)
                val = ", ".join(v) if isinstance(v, list) else self.lang.translate_value(v, raw=True)
                rows_html += f"<tr><th>{label}</th><td>{val}</td></tr>"
            return rows_html

        ports = data.get("ports", [])
        ports_html = ""
        if ports:
            for p in ports:
                svc = p["service"] if p["service"] else self.lang.get("val_unknown", raw=True)
                ports_html += f"<tr><td><span class='badge'>{p['port']}/TCP</span></td><td>{svc}</td></tr>"
        else:
            ports_html = f"<tr><td colspan='2'>{self.lang.get('no_open_ports', raw=True)}</td></tr>"

        html_content = f"""<!DOCTYPE html>
<html lang="{self.lang.lang_code}" dir="{direction}">
<head>
<meta charset="UTF-8">
<title>NetPhantom Report</title>
<style>
  body {{ background-color: #0d1117; color: #c9d1d9; font-family: Tahoma, Arial, sans-serif; margin: 0; padding: 20px; direction: {direction}; }}
  .container {{ max-width: 900px; margin: auto; }}
  .header {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; text-align: center; margin-bottom: 20px; }}
  .header h1 {{ color: #ff4d4d; margin: 0; letter-spacing: 2px; }}
  .header p {{ color: #e3b341; margin: 5px 0 0; font-weight: bold; }}
  .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 15px 20px; margin-bottom: 20px; }}
  .card h2 {{ color: #58a6ff; border-bottom: 1px solid #30363d; padding-bottom: 8px; margin-top: 0; font-size: 18px; }}
  table {{ width: 100%; border-collapse: collapse; text-align: {align}; }}
  th, td {{ padding: 10px; border-bottom: 1px solid #21262d; }}
  th {{ color: #8b949e; width: 35%; }}
  td {{ color: #f0f6fc; font-weight: bold; }}
  .badge {{ background: #238636; color: #fff; padding: 3px 8px; border-radius: 4px; font-size: 13px; }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>NETPHANTOM</h1>
    <p>{self.lang.get('dev_label', raw=True)}: godemhmd</p>
  </div>
  <div class="card">
    <h2>{self.lang.get('sec_geolocation', raw=True)}</h2>
    <table>{build_rows(data.get('geolocation'))}</table>
  </div>
  <div class="card">
    <h2>{self.lang.get('sec_network', raw=True)}</h2>
    <table>{build_rows(data.get('network'))}</table>
  </div>
  <div class="card">
    <h2>{self.lang.get('sec_security', raw=True)}</h2>
    <table>{build_rows(data.get('security'))}</table>
  </div>
  {"<div class='card'><h2>" + self.lang.get('sec_dns', raw=True) + "</h2><table>" + build_rows(data.get('dns_whois')) + "</table></div>" if data.get('dns_whois') else ""}
  <div class="card">
    <h2>{self.lang.get('sec_ports', raw=True)}</h2>
    <table>
      <tr><th>{self.lang.get('port_header', raw=True)}</th><th>{self.lang.get('service_header', raw=True)}</th></tr>
      {ports_html}
    </table>
  </div>
</div>
</body>
</html>"""

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)
