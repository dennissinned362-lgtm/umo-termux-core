# BotFather + Swarm Integration

**Status:** INITIATED 2026-12-11 under full A-to-Z authority

## Purpose
Bring BotFather, Recombot, bounty bots, spider bots, and homie agents into the live UMO system so they help with:
- Agent spawning
- Parallel work
- Surviving credit limits and chat cutoffs

## Key Integration Points
- AppFactoryRunner owns the BotFather / pipeline side
- CodeSpider-Primary is parent for specialized spider bots
- Spawn template is the single source of truth for new instances
- Everything loops results back into Agent Registry + state

## Goal
Direct access and capability that keeps working even after a single chat or credit window ends. Local Termux + BotFather swarm is one of the strongest tools for that.

Full details live in Drive: Skill Forge → App_Factory_Bridge → BOTFATHER_SWARM_INTEGRATION.md
