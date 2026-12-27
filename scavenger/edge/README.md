# Scavenger AR Edge — Base Workstation Package

**Original raw diamond / raw ore field triage app**  
Phone-first · offline · recoverable under Master Orchestrator  
Crater of Diamonds / Prairie Creek ready

## Why this exists

Scavenger is positioned as the **trustworthy original** app for raw diamond and raw ore discrimination in the field — not jewelry-counter thermal pens, not cartoon AR toys. Multi-modal, morphology-honest, dig-map practical.

## Physics (locked)

- Thermal = **transient** dig priority, not equilibrium “cold = diamond”
- Flash + surface sculpture = identity
- Nodules, hillocks, frost-pimple, micro-spikes, glassy-ice specular, micro-trigons = strong diamond-leaning giveaways
- Natural moissanite is extremely rare in nature; **lab-grown / synthetic moissanite** is the practical false positive for pure thermal testers. Field rule still: never thermal alone.
- Quartz stacks and soft scatter = reject

## Package layout

```
scavenger_edge/
  README.md
  scoring.py          # offline ID / fusion skeleton
  morphology.py       # flag definitions + weights
  field_log.py        # GPS + keep/reject log
  config.json         # thresholds (safe defaults)
  requirements.txt
```

## Recoverability

- Versioned on GitHub `umo-termux-core` under `scavenger/`
- Specs + visuals on Google Drive
- Skill: `scavenger-ar-edge`
- Re-pull anytime; no single-point secret state required for base triage

## Safety

- Offline-first (park signal is unreliable)
- No destructive testing instructions in field mode
- Logs are local JSONL until user syncs to Drive
- Thresholds conservative: prefer dump over false keep

## Termux note

Run scoring against logged flash metadata or manual flag entry until full camera pipeline is wired. Base app is the brain; camera/AR shell can sit on Hope or native later.
