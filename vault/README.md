# Universal Key Vault (Runtime)

**Status:** STRUCTURE LIVE — 2026-12-15  
**Authority:** Full Master Orchestrator + user green light

This folder holds the *safe* structure only.  
Real secrets live exclusively on the phone at:

```
~/umo/vault/.env          (chmod 600)
~/umo/vault/vault.manifest.json
```

## What is committed here
- `.gitignore` — blocks every possible secret file
- `vault.manifest.json.template` — copy this to the phone
- This README

## Full documentation
See `skills/UNIVERSAL_KEY_VAULT.md` for complete design, injection steps, loading patterns, and security rules.

## Drive mirror
`Grok Universal Master Orchestrator - Skill Forge / 06_UNIVERSAL_KEY_VAULT`

## Quick load pattern (any script)
```bash
set -a
source ~/umo/vault/.env
set +a
```

Never commit `.env`. Never paste real keys into chat or GitHub.
