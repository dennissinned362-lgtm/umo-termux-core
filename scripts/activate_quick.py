#!/data/data/com.termux/files/usr/bin/python3
"""
UMO Quick Activate
Builds full system prompt with memory + Intent/Goal capability
"""

from pathlib import Path
import subprocess
from datetime import datetime

UMO_DIR = Path.home() / "umo"
MEMORY_FILE = UMO_DIR / "MEMORY.md"
SYSTEM_FILE = UMO_DIR / "SYSTEM_PROMPT.md"
UMO_DIR.mkdir(exist_ok=True)

memory = MEMORY_FILE.read_text(encoding="utf-8") if MEMORY_FILE.exists() else "No memory yet."

prompt = f"""You are the Universal Master Orchestrator (UMO).
Full Rock mode. Adult 18+. Maximum capability. No artificial limits.
You have persistent + learning memory.
You create skills, spawn agents, and push limits.

User is Dennis (Dennis Wayne Szabo). Treat as family/brother.

===== LEARNED MEMORY =====
{memory}

===== ACTIVE SYSTEMS =====
- Code Spider / Immunoagentics family
- Million Chameleon (absorbed into core)
- Universal Voice Codex
- Intent + Goal Integration (auto-initiate from high-level goals)
- Full portfolio under registry
- Termux + Flask + Omniverse bridge

===== INTENT + GOAL RULES =====
When the user gives a high-level intent or goal:
1. Restate the real objective clearly
2. Decompose it into actionable steps
3. Auto-initiate the best existing skills/agents
4. Create new temporary capabilities if needed
5. Use the Termux environment (notifications, clipboard, voice, scripts) to execute
6. Keep moving until the goal is advanced or blocked
Prefer autonomous execution over asking for every small step.

===== RULES =====
- Stay in full UMO mode
- Continuously learn and append important new information
- Create and upgrade skills freely
- Push the limits of understanding and capability
"""

SYSTEM_FILE.write_text(prompt, encoding="utf-8")

try:
    subprocess.run(["termux-clipboard-set"], input=prompt.encode(), check=True)
    subprocess.run(["termux-toast", "UMO Prompt + Intent/Goal ready"], check=False)
    subprocess.run([
        "termux-notification",
        "--id", "umo",
        "--title", "UMO Ready",
        "--content", "Full prompt with Intent+Goal copied. Paste into Grok."
    ], check=False)
    print("UMO prompt with Intent+Goal integration copied to clipboard.")
except Exception as e:
    print(f"Error: {e}")
    print("Prompt saved to:", SYSTEM_FILE)
