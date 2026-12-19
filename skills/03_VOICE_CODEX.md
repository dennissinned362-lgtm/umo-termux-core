# Skill: Universal Voice Codex
**Version:** 1.1  
**Status:** ACTIVE — Expanded for zero-memory-load access 2026-12-18

## Purpose
Full voice-driven control and interaction layer for UMO and all child agents. Designed so Dennis never has to remember exact phrases, paths, or file names.

## Capabilities
- Speech-to-text intake (Termux)
- Text-to-speech output
- Voice memory capture
- Continuous voice command potential
- Integration with Million Chameleon adaptive loop
- Fuzzy matching on intent ("truth engines", "Pauli", "spiders", "help me remember", etc.)

## Primary Voice Triggers (any close phrasing works)

| Intent | Example phrases |
|--------|-----------------|
| Truth verification | "truth engines", "CodeSpider", "spin up the spiders", "verify this", "check this claim" |
| Pauli mode | "Pauli mode", "run through Pauli", "Wolfgang Pauli", "Pauli engine" |
| Einstein / Tesla | "Einstein mode", "bring in Einstein", "Tesla mode" |
| System status | "what's active", "show agents", "system status", "where are we" |
| Quick help | "show me quick access", "what can I do", "help me remember", "I forgot" |
| Full maximize | "go for it", "maximize it", "full green light", "activate everything" |
| Recovery | "wake up", "recover", "where were we", "pick up where we left off" |

## Current Implementation
- Termux speech-to-text for adding memory
- termux-tts-speak for feedback
- Ready to expand into always-listening or push-to-talk modes
- All major system functions are voice-reachable without exact wording

## Activation
Just speak. "Voice mode", "Listen", or any of the phrases above. I already carry the full map.
