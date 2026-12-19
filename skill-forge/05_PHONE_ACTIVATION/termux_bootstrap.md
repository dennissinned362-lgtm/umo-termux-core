# Termux Bootstrap Package — Phone Activation

**Purpose:** One-time and recovery scripts so the Universal Master Orchestrator can be driven from Termux on the phone.

## Quick Start Commands (copy-paste ready)

### 1. Create working directory
```bash
mkdir -p ~/umo && cd ~/umo
```

### 2. Pull latest state
```bash
git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
cd umo-termux-core
git pull
```

### 3. Minimal state viewer
```bash
cat skill-forge/03_MEMORY_AND_GOALS/state.json | python -m json.tool
```

### 4. Simple menu skeleton (save as menu.sh)
```bash
#!/data/data/com.termux/files/usr/bin/bash
echo "=== Universal Master Orchestrator ==="
echo "1) View Portfolio Registry"
echo "2) List Skill Forge skills"
echo "3) List Orchestrator agents"
echo "4) Show system_map.md"
echo "5) Show current state.json"
echo "6) Open codespider folder"
echo "7) Exit"
read -p "Choice: " c
case $c in
  1) echo "Portfolio view — implement Drive list or local index";;
  2) ls skill-forge/02_SKILLS/ 2>/dev/null || echo "Skills folder not present";;
  3) echo "Agents: CodeSpider-Primary (ACTIVE), AppFactoryRunner (ACTIVE), DriveIndexer (ACTIVE)";;
  4) cat skill-forge/01_CORE_WORKFLOW/system_map.md 2>/dev/null || echo "system_map not found";;
  5) cat skill-forge/03_MEMORY_AND_GOALS/state.json 2>/dev/null | python -m json.tool;;
  6) ls codespider/ 2>/dev/null || echo "codespider not found";;
  7) exit 0;;
  *) echo "Invalid";;
esac
```

Make executable:
```bash
chmod +x menu.sh
./menu.sh
```

## Recovery Pattern (wakeboard)

When a chat cuts off, the recovery message should include:
- Current state.json snapshot
- Active agents list
- Highest-leverage next actions
- Link or path to Skill Forge root

## Notes

- Prefer non-destructive commands.
- Always explain what a command will do before the user runs it when it has side effects.
- Future: local Python agents that can call back into the Orchestrator via voice or clipboard.