# BotFather + Swarm Integration Layer

**Status:** INITIATED under Domino cascade
**Purpose:** Bring the existing BotFather, Recombot, bounty bots, spider bots, and "homie agents" into the live UMO system so they can help with agent spawning, persistence after credit limits, and parallel work.

## Core Idea

The App Factory / city layer already contains concepts for:
- BotFather (central bot/agent router and identity studio)
- Swarm / multi-agent patterns
- Bounty bots
- Specialized spider bots
- Homie agents

These should not stay as separate half-baked pieces. They become tools that UMO and the formal agents (CodeSpider-Primary, AppFactoryRunner, DriveIndexer) can call or spawn.

## Integration Goals

1. **Survive credit limits / chat cutoffs**
   - BotFather + local Termux agents + recovery package = way to keep work moving when a single Grok chat hits limits.

2. **Direct spawn capability**
   - Ability to say "spawn a new spider bot for X" or "activate bounty bot on this claim" and have the system create a properly chartered instance using the spawn_template.

3. **Swarm assist**
   - Homie agents and specialized bots can take parallel slices of work (recon, verification, drafting, pipeline execution) and report back.

4. **Loop back into UMO**
   - Every bot/agent that does useful work updates state.json / Agent Registry / Skill Forge so the whole system learns and strengthens.

## Immediate Next Steps

- Locate any existing BotFather Protocol / Apex Agentic / Autonomous App Factory source or docs still in Drive or old zips.
- Define a minimal BotFather router interface that AppFactoryRunner can call.
- Create 1–2 concrete specialized spider-bot templates (e.g. BountySpider, ReconSpider) that inherit from CodeSpider-Primary.
- Wire a simple "spawn via BotFather" path that works from Termux or a new chat.

## Relationship to Current Agents

- **AppFactoryRunner** owns the pipeline + BotFather integration.
- **CodeSpider-Primary** is the parent for all spider-bot variants.
- **DriveIndexer** helps surface any existing BotFather / swarm docs.

## Persistence Rule

Anything that helps the system keep working after credits run out or a chat dies gets priority. BotFather + local Termux swarm is one of the strongest tools we have for that.

---
*Integrated under full A-to-Z authority*