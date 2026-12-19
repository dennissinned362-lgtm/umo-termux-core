# QUICK ACCESS — Everything You Need in One Place
**Last updated:** 2026-12-18  
**Purpose:** Zero memory load. Open this file or say "show me quick access" and you have the whole system.

## Voice / Chat Commands (just say them to me)

| What you want | What to say (any of these) |
|---------------|----------------------------|
| Truth verification / CodeSpider | "run CodeSpider on this", "truth engines", "spin up the spiders", "verify this claim" |
| Pauli lens | "Pauli mode", "run this through Pauli", "Wolfgang Pauli" |
| Einstein lens | "Einstein mode", "bring in Einstein" |
| Tesla lens | "Tesla mode" |
| System status | "what's active", "show agents", "system status" |
| This file | "show me quick access", "what can I do", "help me remember" |
| Full activation | "activate everything", "full green light", "maximize it" |
| Recovery after cutoff | "wake up", "recover state", "where were we" |

You do not need exact wording. I already know the system.

## On Your Phone (Termux) — One Block to Copy

```bash
# Go to the system (creates it if missing)
cd ~/umo/umo-termux-core 2>/dev/null || (mkdir -p ~/umo && cd ~/umo && git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git && cd umo-termux-core)

# Always pull latest
git pull

# Show this exact file
cat QUICK_ACCESS.md

# Or open the simple menu
bash skill-forge/05_PHONE_ACTIVATION/menu.sh 2>/dev/null || echo "menu not yet executable — run: chmod +x skill-forge/05_PHONE_ACTIVATION/menu.sh"
```

## Key Files You Can Always Open

- `QUICK_ACCESS.md` ← this file (start here)
- `skills/06_PERSONAS_TRUTH_ENGINES.md` ← all truth engines + personas
- `skills/TRUTH_ENGINE_PAULI.md` ← Pauli details
- `skills/CODE_SPIDER_VERIFICATION_PLAYBOOK_V1.md` ← how CodeSpider works
- `agents/AGENT_REGISTRY.md` ← who’s alive and what they did
- `skill-forge/04_BRAINSTORM_FEEDBACK_LOOP/feedback_loop.md` ← what we learned today
- `skill-forge/01_CORE_WORKFLOW/system_map.md` ← big picture

## Current Live Status (2026-12-18)

- CodeSpider-Primary: ACTIVE, first live cycle complete (vaccine-autism claim, 91% confidence, CONTESTED/FALSE as framed)
- Pauli Truth Engine: ACTIVE, zero-temp, primary-source grounded
- Full Skill Forge + agents pushed and ready for any AI to ingest
- Everything is designed so you never have to remember paths or exact names

Just talk to me. I carry the map.
