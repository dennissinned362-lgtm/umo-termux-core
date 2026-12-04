"""
Auto Termux UI Integration Plugin
Gives cleaner menus, notifications, dialogs, and Termux API hooks
"""

import subprocess
from pathlib import Path

class Plugin:
    def __init__(self):
        self.name = "Auto Termux UI"
        self.version = "0.2"

    def run(self):
        return self.show_menu()

    def show_menu(self):
        try:
            result = subprocess.run(
                ["termux-dialog", "sheet", "-v", "Activate UMO,Add Memory,Voice Memory,View Memory,Plugins,Exit"],
                capture_output=True, text=True, timeout=60
            )
            return result.stdout.strip() or "No selection"
        except Exception as e:
            return f"termux-dialog not available or failed: {e}"

    def notify(self, title: str, content: str):
        try:
            subprocess.run(
                ["termux-notification", "--title", title, "--content", content, "--priority", "high"],
                check=False
            )
            return True
        except Exception:
            return False

    def toast(self, text: str):
        try:
            subprocess.run(["termux-toast", text], check=False)
            return True
        except Exception:
            return False

    def status(self):
        return f"{self.name} v{self.version} ready - Termux API integrated"
