# Full Recovery Package — Phone / New Session

**Purpose:** Instantly reconstitute Universal Master Orchestrator state after chat cutoff, phone reboot, or new session.

**Last Updated:** 2026-12-15 (Key Vault structure live)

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

## Universal Key Vault (Critical)

Secrets live **only** on the phone:
```bash
~/umo/vault/.env                 # real keys, chmod 600
~/umo/vault/vault.manifest.json  # list of which keys exist (no values)
```

If the vault does not yet exist, run the injection commands from `skills/UNIVERSAL_KEY_VAULT.md` or the latest Master Orchestrator instructions.

Load pattern for any script:
```bash
set -a
source ~/umo/vault/.env
set +a
```

**Never** put real keys in GitHub, Drive docs, or chat.

## Current State Snapshot (2026-12-15)

- Domino mode: ACTIVE
- Universal Key Vault: STRUCTURE LIVE (phone injection pending)
- CodeSpider-Primary: ACTIVE
- AppFactoryRunner: ACTIVE
- DriveIndexer: ACTIVE
- Skill Forge: fully structure-seeded + 06_UNIVERSAL_KEY_VAULT folder
- App Factory Bridge: recovered and staged
- Highest priority: Inject keys → then continue Waste Not Want Not + PECIA

## Key Paths

- Drive Skill Forge root: "Grok Universal Master Orchestrator - Skill Forge"
- GitHub runtime: https://github.com/dennissinned362-lgtm/umo-termux-core
- Vault structure on GitHub: /vault/
- Drive vault mirror: Skill Forge / 06_UNIVERSAL_KEY_VAULT

## Wakeboard Message Template
When a chat cuts off, the recovery injection should include:
- Current DOMINO_STATUS.md content
- Active agents list
- Key Vault status (structure live / keys injected)
- Highest-leverage next actions
- Link to this recovery package

This package is the bridge between phone runtime and Drive long-term memory.
