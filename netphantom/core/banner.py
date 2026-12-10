import os
from colorama import Fore, Style, init

init(autoreset=True)

class UIRenderer:
    def __init__(self, lang_manager):
        self.lang = lang_manager
        self.version = self._get_version()

    def _get_version(self):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        version_path = os.path.join(base_dir, "VERSION")
        try:
            with open(version_path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except Exception:
            return "2.0.0"

    def print_banner(self):
        logo = r"""
  _   _ _____ _____ ____  _   _    _    _   _ _____ ___  __  __ 

 | \ | | ____|_   _|  _ \| | | |  / \  | \ | |_   _/ _ \|  \/  |
 |  \| |  _|   | | | |_) | |_| | / _ \ |  \| | | || | | | |\/| |
 | |\  | |___  | | |  __/|  _  |/ ___ \| |\  | | || |_| | |  | |
 |_| \_|_____| |_| |_|   |_| |_/_/   \_\_| \_| |_| \___/|_|  |_|
"""
        print(Fore.RED + Style.BRIGHT + logo)
        
        dev_label = self.lang.get("dev_label")
        ver_label = self.lang.get("version_label")
        
        if self.lang.lang_code == "ar":
            print(Fore.YELLOW + Style.BRIGHT + "  ==============================================================")
            print(Fore.YELLOW + Style.BRIGHT + f"    {dev_label}: godemhmd  |  {ver_label}: {self.version}  |  شبح الشبكة")
            print(Fore.YELLOW + Style.BRIGHT + "  ==============================================================\n")
        else:
            print(Fore.YELLOW + Style.BRIGHT + "  ==============================================================")
            print(Fore.YELLOW + Style.BRIGHT + f"    {dev_label}: godemhmd  |  {ver_label}: {self.version}  |  OSINT & Port Recon")
            print(Fore.YELLOW + Style.BRIGHT + "  ==============================================================\n")

    def print_section(self, section_key):
        title = self.lang.get(section_key)
        plus = Fore.GREEN + Style.BRIGHT + "[+]" + Style.RESET_ALL
        line = Fore.WHITE + "---------------" + Style.RESET_ALL
        sec_title = Fore.CYAN + Style.BRIGHT + f"[{title}]" + Style.RESET_ALL
        print(f"\n{plus} {line}{sec_title}")

    def print_field(self, label_key, value, is_raw_value=False):
        label = self.lang.get(label_key)
        formatted_val = value if is_raw_value else self.lang.translate_value(value)
        plus = Fore.GREEN + Style.BRIGHT + "[+]" + Style.RESET_ALL
        
        if self.lang.lang_code == "ar":
            print(f"{plus} {Fore.WHITE}{formatted_val:<28} : {Fore.YELLOW}{label}")
        else:
            print(f"{plus} {Fore.WHITE}{label:<25} : {Fore.YELLOW}{formatted_val}")

    def print_status(self, message_key, extra=""):
        msg = self.lang.get(message_key)
        star = Fore.BLUE + Style.BRIGHT + "[*]" + Style.RESET_ALL
        if extra:
            print(f"{star} {Fore.WHITE}{msg}: {Fore.CYAN}{extra}")
        else:
            print(f"{star} {Fore.WHITE}{msg}")

    def print_error(self, message_key):
        msg = self.lang.get(message_key)
        excl = Fore.RED + Style.BRIGHT + "[!]" + Style.RESET_ALL
        print(f"{excl} {Fore.RED}{msg}")
