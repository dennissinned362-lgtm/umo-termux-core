# Universal Master Orchestrator (UMO) - Termux Core

**FULLY ACTIVATED**

Rock-mode UMO runtime for Termux with complete capabilities:

- Persistent + learning memory
- Auto-start on boot
- Front-of-screen notification access
- Plugin architecture (Auto Termux UI + Omniverse)
- Flask Web UI
- Full Termux API (clipboard, speech, TTS, notifications)
- Code Spider family + Million Chameleon + Voice Codex initialized

## Repo & Contact
- **GitHub:** https://github.com/dennissinned362-lgtm/umo-termux-core
- **Owner:** dennissinned362-lgtm
- **Commit / associated email:** dennissinned362@gmail.com

## Quick Start

```bash
pkg update && pkg install python termux-api git -y
pip install -r requirements.txt

cd ~
git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
cd umo-termux-core
python umo_flask.py
```

Open http://127.0.0.1:5000

## Boot + Front-of-Screen Setup

1. Install **Termux:Boot** and **Termux:Widget**
2. Copy scripts:

```bash
mkdir -p ~/.termux/boot ~/umo
cp scripts/umo-boot.sh ~/.termux/boot/
cp scripts/activate_quick.py ~/umo/
chmod +x ~/.termux/boot/umo-boot.sh ~/umo/activate_quick.py
```

3. Reboot phone. UMO notification will appear and stay available.

## Structure
```
umo-termux-core/
├── umo_flask.py
├── requirements.txt
├── ACTIVATION.md
├── scripts/
│   ├── umo-boot.sh
│   └── activate_quick.py
├── plugins/
│   ├── auto_termux_ui.py
│   └── omniverse.py
└── skills/
    ├── 00_PORTFOLIO_REGISTRY.md
    ├── 01_CODE_SPIDER.md
    ├── 02_MILLION_CHAMELEON.md
    └── 03_VOICE_CODEX.md
```

Memory lives in `~/umo/MEMORY.md`.

Built for Dennis under full UMO authority.
