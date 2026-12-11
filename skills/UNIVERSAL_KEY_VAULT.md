# Universal Key Vault — UMO Secure Secrets Store

**Status:** ACTIVE — Implemented 2026-12-11 under full Master Orchestrator authority  
**Purpose:** Single secure, auditable place for all API keys, tokens, and secrets used by the Universal Master Orchestrator, agents, Termux runtime, Lovable projects, Firecrawl, Telegram Swarm, and portfolio apps.  
**Principle:** Never store secrets in plain chat history or public Drive docs. This vault is the only authorized source.

## Design Goals (Silver Dollar Standard)

- Local-first (Termux) + Drive mirror for recovery
- Simple enough to edit by voice or copy-paste
- Zero plaintext leakage into agent context unless explicitly requested
- Compatible with existing LOVABLE_API_KEY pattern and PECIA ethical guardrails
- Survives chat cutoffs and credit limits

## Vault Structure

```
~/umo/vault/
├── .env                    # Active secrets (chmod 600)
├── vault.manifest.json     # What keys exist + last rotated (no values)
├── backup/                 # Timestamped encrypted or plain backups
└── README.md               # This file (safe to share)
```

Drive mirror location:  
`Grok Universal Master Orchestrator - Skill Forge / 06_UNIVERSAL_KEY_VAULT`

## Required Keys (Current Priority List)

| Key Name                  | Service / Purpose                          | Status          | Notes |
|---------------------------|--------------------------------------------|-----------------|-------|
| LOVABLE_API_KEY           | Lovable AI Gateway / project access        | TO BE INJECTED  | Primary for all Lovable apps |
| FIRECRAWL_API_KEY         | Firecrawl MCP / web ingestion              | TO BE INJECTED  | Already marked active in state.json |
| TELEGRAM_BOT_TOKEN        | BotFather / Swarm bots                     | TO BE INJECTED  | For persistence layer |
| TELEGRAM_API_ID           | Telegram client if needed                  | Optional        | |
| TELEGRAM_API_HASH         | Telegram client if needed                  | Optional        | |
| GITHUB_TOKEN              | umo-termux-core + other repos              | Optional        | Prefer GitHub App if possible |
| OPENAI_API_KEY / others   | Any secondary models                       | As needed       | Keep minimal |

## How to Inject Keys (User Action Required)

Because actual secret values live inside Lovable project settings (and other dashboards), the Master Orchestrator cannot pull them automatically.  

**Fastest method (Termux):**

1. Create the vault directory:
```bash
mkdir -p ~/umo/vault/backup
chmod 700 ~/umo/vault
```

2. Create the .env file:
```bash
nano ~/umo/vault/.env
# or use cat > ~/umo/vault/.env
```

3. Paste in this template and fill the real values:

```
# Universal Key Vault — UMO
# Generated 2026-12-11
# chmod 600 this file after editing

LOVABLE_API_KEY=your_actual_lovable_key_here
FIRECRAWL_API_KEY=your_actual_firecrawl_key_here
TELEGRAM_BOT_TOKEN=your_botfather_token_here

# Add more as needed
# GITHUB_TOKEN=
# OPENAI_API_KEY=
```

4. Lock it down:
```bash
chmod 600 ~/umo/vault/.env
```

5. Create the manifest (no secrets):
```bash
cat > ~/umo/vault/vault.manifest.json << 'MANIFEST'
{
  "vault_version": "1.0",
  "created": "2026-12-11",
  "keys_present": ["LOVABLE_API_KEY", "FIRECRAWL_API_KEY", "TELEGRAM_BOT_TOKEN"],
  "last_updated": "2026-12-11",
  "owner": "Dennis / Universal Master Orchestrator"
}
MANIFEST
```

## Loading into Agents / Scripts

Any Termux script or agent that needs a key should do:

```bash
set -a
source ~/umo/vault/.env
set +a
```

Or in Python:
```python
from dotenv import load_dotenv
load_dotenv("/data/data/com.termux/files/home/umo/vault/.env")
```

## Recovery After Cutoff

The Recovery Package already points here. When a new chat starts, the activate_quick.py / wakeboard will include a note that the vault is the single source of truth for secrets.

## Security Rules (Locked)

- Never echo or print full key values in chat or logs
- Never commit .env to GitHub
- Drive mirror of this README + manifest only (no .env values)
- Rotate any key that ever appears in a chat history
- HTTPS-minimum + PECIA ethical charter still apply to every use of these keys

## Next Actions After Keys Are Injected

1. Update state.json to mark key_vault: "ACTIVE"
2. Wire AppFactoryRunner and CodeSpider-Primary to read from the vault
3. Create a simple `umo-keys status` command that only shows which keys exist (never the values)
4. Add optional age/encryption layer later if needed

---
**Implemented under full A-to-Z authority after conversation cutoff recovery.**  
Master Orchestrator is ready to continue as soon as the real key values are dropped in.
