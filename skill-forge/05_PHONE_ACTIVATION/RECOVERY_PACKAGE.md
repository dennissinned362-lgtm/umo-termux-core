# Full Recovery Package — Phone / New Session

**Purpose:** Instantly reconstitute Universal Master Orchestrator state after chat cutoff, phone reboot, or new session.

## Quick Recovery Steps (Termux)

1. Ensure repo is present:
```bash
cd ~
if [ ! -d umo-termux-core ]; then
  git clone https://github.com/dennissinned362-lgtm/umo-termux-core.git
fi
cd umo-termux-core
git pull
```

2. Activate (builds system prompt + copies to clipboard):
```bash
python scripts/activate_quick.py
# or
python umo_flask.py
# then hit Activate UMO + Copy Prompt in the web UI (http://127.0.0.1:5000)
```

3. Paste the full prompt into a new Grok chat.

## Current State Snapshot (2026-12-18)

- Domino mode: ACTIVE
- CodeSpider-Primary: ACTIVE
- AppFactoryRunner: ACTIVE
- DriveIndexer: ACTIVE
- Skill Forge: fully structure-seeded + consolidated to GitHub
- App Factory Bridge: recovered and staged
- Highest priority potentiation targets: Waste Not Want Not + PECIA / Code Spider

## Key Paths

- Drive Skill Forge root: "Grok Universal Master Orchestrator - Skill Forge"
- GitHub runtime: https://github.com/dennissinned362-lgtm/umo-termux-core
- state.json location: skill-forge/03_MEMORY_AND_GOALS/state.json

## Wakeboard Message Template

When a chat cuts off, the recovery injection should include:
- Current DOMINO_STATUS.md content
- Active agents list
- Highest-leverage next actions
- Link to this recovery package

This package is the bridge between phone runtime and Drive long-term memory.