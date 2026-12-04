# Universal Master Orchestrator (UMO) - Termux Core

Full Rock-mode UMO runtime for Termux with:
- Persistent memory system
- Plugin architecture (Auto Termux UI + Omniverse ready)
- **Flask Web UI**
- Voice input + Clipboard
- Local code execution

## Quick Start on Termux

```bash
pkg update && pkg install python termux-api git -y
pip install flask rich
cd ~
git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
cd umo-termux-core
python umo_flask.py
```

Open the URL it prints (usually `http://127.0.0.1:5000`) in your phone browser.

## Features
- Activate full UMO system prompt → auto copy to clipboard
- Add text or voice memories
- View memory
- Plugin system ready for Omniverse and other apps
- Clean mobile-friendly web interface

Built for Dennis by the Universal Master Orchestrator.
