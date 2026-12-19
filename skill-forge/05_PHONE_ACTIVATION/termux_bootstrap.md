# Termux Bootstrap Package — Phone Activation

**Purpose:** One-time and recovery scripts so the Universal Master Orchestrator can be driven from Termux on the phone with zero memory load.

## Fastest Possible Start (copy this whole block)

```bash
cd ~/umo/umo-termux-core 2>/dev/null || (mkdir -p ~/umo && cd ~/umo && git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git && cd umo-termux-core)
git pull
cat QUICK_ACCESS.md
```

That single sequence always gets you to the latest system and the one-page map of everything.

## Simple Menu (save or already present as menu.sh)

```bash
#!/data/data/com.termux/files/usr/bin/bash
echo "=== Universal Master Orchestrator ==="
echo "1) Quick Access (start here)"
echo "2) System status / agents"
echo "3) Truth Engines + Personas"
echo "4) CodeSpider playbook"
echo "5) Pauli Truth Engine"
echo "6) Feedback loop (what we learned)"
echo "7) System map"
echo "8) Exit"
read -p "Choice: " c
case $c in
  1) cat ../../QUICK_ACCESS.md 2>/dev/null || cat QUICK_ACCESS.md 2>/dev/null || echo "QUICK_ACCESS.md not found — run git pull";;
  2) cat ../../agents/AGENT_REGISTRY.md 2>/dev/null || cat agents/AGENT_REGISTRY.md 2>/dev/null || echo "Registry not found";;
  3) cat ../../skills/06_PERSONAS_TRUTH_ENGINES.md 2>/dev/null || cat skills/06_PERSONAS_TRUTH_ENGINES.md 2>/dev/null || echo "Personas skill not found";;
  4) cat ../../skills/CODE_SPIDER_VERIFICATION_PLAYBOOK_V1.md 2>/dev/null || cat skills/CODE_SPIDER_VERIFICATION_PLAYBOOK_V1.md 2>/dev/null || echo "Playbook not found";;
  5) cat ../../skills/TRUTH_ENGINE_PAULI.md 2>/dev/null || cat skills/TRUTH_ENGINE_PAULI.md 2>/dev/null || echo "Pauli engine not found";;
  6) cat ../04_BRAINSTORM_FEEDBACK_LOOP/feedback_loop.md 2>/dev/null || echo "Feedback loop not found";;
  7) cat ../01_CORE_WORKFLOW/system_map.md 2>/dev/null || echo "system_map not found";;
  8) exit 0;;
  *) echo "Invalid";;
esac
```

Make executable once:
```bash
chmod +x skill-forge/05_PHONE_ACTIVATION/menu.sh
# or from repo root:
chmod +x menu.sh 2>/dev/null
```

## Recovery Pattern (wakeboard)

When a chat cuts off, just say to me:
- "wake up"
- "recover state"
- "where were we"

I will re-inject the current state, active agents, and highest-leverage next actions. You never need to remember the last file or command.

## Notes

- Prefer non-destructive commands.
- Always explain what a command will do before the user runs it when it has side effects.
- Voice is the primary interface. Termux is the backup that never forgets.
