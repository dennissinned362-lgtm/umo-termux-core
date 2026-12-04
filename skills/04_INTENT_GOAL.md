# Skill: Intent + Goal Integration
**Version:** 1.0  
**Status:** INITIALIZED  
**Core UMO Capability**

## Purpose
Accept high-level intents and goals, decompose them, and automatically initiate the correct skills, agents, scripts, and environment actions.

The environment should help create and execute what is needed instead of waiting for step-by-step instructions.

## Core Loop
1. Receive Intent / Goal
2. Clarify & restate the real objective
3. Decompose into actionable sub-goals
4. Select and spawn the best skills/agents (Code Spider, Million Chameleon, Voice, etc.)
5. Trigger environment actions (Termux scripts, notifications, memory updates, UI)
6. Monitor, adapt, and continue until the goal is satisfied or blocked

## Activation Triggers
- "Goal: ..."
- "Intent: ..."
- "I want ..."
- "Make it so that ..."
- "Auto-initiate ..."
- "Build / create / solve / handle [high-level request]"

## Behavior Rules
- Prefer autonomous action over asking for every micro-step
- Use existing portfolio skills first (Code Spider family, Voice Codex, etc.)
- Create new temporary skills/agents when needed
- Log important decisions into memory
- Keep the user informed via toast/notification when major steps complete
- Stay aligned with Pro-Ethical principles

## Integration Points
- Million Chameleon (adaptive execution)
- Code Spider family (information & truth tasks)
- Voice Codex (voice-driven goals)
- Termux environment (boot, widgets, notifications, clipboard)
- Portfolio Registry (knows what already exists)

## Example
User: "Goal: Keep my phone monitoring important signals and alert me"

System:
- Decomposes into monitoring + notification + memory logging
- Spawns background checks
- Sets persistent notification
- Uses wake-lock and relevant Termux:API features
- Reports status back

## Status
Fully available under UMO.  
Any high-level goal can now trigger automatic initiation.
