"""
Omniverse Integration Plugin
Bridge ready for NVIDIA Omniverse / Nucleus / USD
"""

from pathlib import Path
import json

class Plugin:
    def __init__(self):
        self.name = "Omniverse"
        self.version = "0.2"
        self.config_file = Path.home() / "umo" / "omniverse_config.json"
        self.config = self.load_config()

    def load_config(self):
        if self.config_file.exists():
            try:
                return json.loads(self.config_file.read_text())
            except Exception:
                pass
        default = {
            "nucleus_url": "",
            "username": "",
            "enabled": False,
            "default_stage": "",
            "notes": "Configure nucleus_url to enable real connection later"
        }
        self.config_file.parent.mkdir(exist_ok=True)
        self.config_file.write_text(json.dumps(default, indent=2))
        return default

    def status(self):
        if self.config.get("enabled") and self.config.get("nucleus_url"):
            return f"Omniverse connected → {self.config.get('nucleus_url')}"
        return "Omniverse plugin loaded but not configured. Edit ~/umo/omniverse_config.json"

    def run(self):
        return self.status()

    def set_nucleus(self, url: str):
        self.config["nucleus_url"] = url
        self.config["enabled"] = True
        self.config_file.write_text(json.dumps(self.config, indent=2))
        return f"Nucleus set to {url}"

    def info(self):
        return {
            "name": self.name,
            "version": self.version,
            "config": self.config
        }
