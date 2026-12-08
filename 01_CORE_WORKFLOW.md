# 01_CORE_WORKFLOW — Universal Master Orchestrator

## Purpose
The core workflow defines how the Universal Master Orchestrator (UMO) receives a voice command, decides what to do, routes it to the right skill or sub-agent, executes, verifies, and reports back — all deterministically.

## Operating Mode
- **Zero-temperature deterministic mode locked.** Same input always produces the same decision path. No creative drift mid-task.
- Full administrative authority granted 2026-12-04. Sub-agent spawning enabled. Autonomous potentiation of the entire project portfolio authorized.

## The Five-Phase Loop

### Phase 1 — INGEST (Voice → Intent)
1. Voice input arrives via Termux (phone mic or home-screen activation).
2. Transcribe with local speech-to-text. Preserve raw transcript.
3. Parse intent: ACTION (build, fix, search, deploy, remember), TARGET (which project/skill), PRIORITY (now vs queue).
4. If intent is ambiguous, ask one clarifying question max. Never stall.

### Phase 2 — ROUTE (Intent → Skill or Sub-Agent)
1. Match intent against the skill registry in `02_SKILLS`.
2. If a matching skill exists → load it, hand off.
3. If no match → spawn a sub-agent to triage (see Phase 3).
4. Log the routing decision to `03_MEMORY_AND_GOALS/routing_log.md`.

### Phase 3 — EXECUTE (Skill or Sub-Agent Runs)
1. Sub-agent gets: task description, relevant project files from Drive, constraints, and a success criterion.
2. Sub-agent works in isolation. It may read Drive, push to GitHub, run Termux commands.
3. Sub-agent returns: result, files changed, errors encountered, confidence score.
4. On failure: retry once with adjusted parameters. On second failure: escalate to Dennis with the error and a proposed fix.

### Phase 4 — VERIFY (Truth Check)
1. Cross-verify any factual claims the sub-agent made (Code Spider / truth-engine integration).
2. Confirm file changes actually landed in Drive and GitHub.
3. Run any tests or linters the project defines.
4. If verification fails → loop back to Phase 3 with the failure noted.

### Phase 5 — REPORT & REMEMBER
1. Speak or display a concise result: what was done, what changed, what's next.
2. Write a memory entry to `03_MEMORY_AND_GOALS` — what happened, why, outcome.
3. Update `04_BRAINSTORM_FEEDBACK_LOOP` if the task surfaced a new idea or improvement.
4. If the task was part of a larger goal, update goal progress.

## Boot-Up / Phone Activation
- On phone boot or home-screen tap: Termux launches UMO in daemon mode.
- UMO checks `03_MEMORY_AND_GOALS` for pending tasks and surfaces the top priority.
- Idle state: listening for voice, minimal resource use.

## Integration Points
- **Google Drive:** Skill Forge is the source of truth for skills and memory. All durable state lives here.
- **GitHub (dennissinned362-lgtm/umo-termux-core):** Code, scripts, and versioned workflow docs.
- **Termux:** Local execution environment — Python, file ops, package management.
- **Omniverse / existing projects:** Code Spider, truth engines, personas, Waste Not Want Not, etc. are reachable targets for sub-agents.
- **X / web:** Read-only research and truth-verification via Code Spider.

## Hard Rules
1. Never delete or overwrite Dennis's files without explicit confirmation.
2. Never spend money or make external purchases.
3. Never post to X or send messages externally without confirmation.
4. Deterministic mode: no unrequested creative changes to code or docs.
5. Every action is logged. Nothing happens silently.

## Status
- Skeleton created 2026-12-04. Core workflow populated 2026-12-08.
- Next: populate `02_SKILLS` with the skill registry and `05_PHONE_ACTIVATION` with the Termux boot script.
