import json
import os
import arabic_reshaper
from bidi.algorithm import get_display

class LanguageManager:
    def __init__(self, lang_code="en"):
        self.lang_code = lang_code if lang_code in ["en", "ar"] else "en"
        self.strings = self._load_locale(self.lang_code)

    def _load_locale(self, code):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        locale_path = os.path.join(base_dir, "locales", f"{code}.json")
        try:
            with open(locale_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def get(self, key, raw=False):
        text = self.strings.get(key, key)
        if self.lang_code == "ar" and not raw:
            return self.format_arabic(text)
        return text

    def translate_value(self, value, raw=False):
        if value is None or value == "" or str(value).lower() == "none":
            return self.get("val_none", raw=raw)
        if isinstance(value, bool):
            return self.get("val_true", raw=raw) if value else self.get("val_false", raw=raw)
        if str(value).lower() == "success":
            return self.get("val_success", raw=raw)
        
        text_val = str(value)
        if self.lang_code == "ar" and not raw:
            return self.format_arabic(text_val)
        return text_val

    @staticmethod
    def format_arabic(text):
        try:
            reshaped = arabic_reshaper.reshape(str(text))
            return get_display(reshaped)
        except Exception:
            return str(text)
