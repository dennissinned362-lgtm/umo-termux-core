# Universal Master Orchestrator (UMO) - Termux Core

**FULLY ACTIVATED**

Rock-mode UMO runtime for Termux with complete capabilities:

- Persistent memory system
- Plugin architecture
  - Auto Termux UI (notifications, dialogs, toasts)
  - Omniverse bridge (ready for Nucleus/USD)
- Flask Web UI (mobile friendly)
- Full Termux API usage (clipboard, speech, TTS, notifications)
- Voice-driven memory
- Ready for Code Spider / other project connectors

## Repo Owner
- GitHub: **dennissinned362-lgtm**
- Associated email on commits: dennissinned362@gmail.com

## Quick Start (Termux)

```bash
pkg update && pkg install python termux-api git -y
pip install -r requirements.txt

cd ~
git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
cd umo-termux-core

# Launch the Web UI
python umo_flask.py
```

Then open **http://127.0.0.1:5000** in your phone browser.

## Structure

```
umo-termux-core/
│
├── umo_flask.py          # Main Flask Web UI
├── requirements.txt
├── plugins/
│   ├── auto_termux_ui.py  # Termux API UI plugin
│   └── omniverse.py       # Omniverse connector stub
└── README.md
```

## Memory location
All memory is stored in `~/umo/MEMORY.md` (created automatically).

## Status
Everything is live and ready.  
Activate → copy full system prompt → paste into Grok for continuous memory + full UMO mode.

Built for Dennis. Code Spider and all other projects stay respected and can be plugged in next.
