# CodeSpider Verification Playbook v1

**Status:** ACTIVE  
**Parent:** CodeSpider-Primary  
**Goal:** Produce consistent, auditable, pro-ethical verification reports on claims that carry real-world risk.

## When to Use
- High-virality claims that could escalate conflict or harm
- Claims about people, events, health, security, or public safety that lack clear primary sourcing
- Any claim the user or another agent flags for truth-checking

## Process (Deterministic)

1. **Intake**  
   - Capture the exact claim text  
   - Note source(s) and timestamp if available  
   - Note why it was flagged (risk type)

2. **Primary Source Search**  
   - Prefer original documents, official statements, raw data, timestamps, geolocation, or direct video/audio  
   - Use web search, X search, Drive search as needed  
   - Record every source examined

3. **Cross-Verification**  
   - Look for independent confirmation or contradiction  
   - Check for coordinated amplification patterns if relevant  
   - Note confidence level: High / Medium / Low / Contested / Insufficient Evidence

4. **Risk Assessment (PECIA lens)**  
   - Potential for real-world harm or escalation?  
   - Vulnerable groups affected?  
   - Is the claim being used to inflame rather than inform?

5. **Report Format** (always use this structure)

```
### CodeSpider Verification Report
- **Claim:** [exact text]
- **Intake Source / Date:** 
- **Confidence:** High | Medium | Low | Contested | Insufficient Evidence
- **Summary Finding:** [1-3 sentences]
- **Primary Evidence:**
  - [link or description]
- **Supporting / Contradicting Signals:**
  - 
- **Risk Notes (PECIA):** 
- **Recommended Action:** Monitor | Amplify correction | Escalate to human | Archive
- **Report Timestamp:** 
```

6. **Loop Back**  
   - Save report to Drive or local memory  
   - Update Agent Registry / state if the claim reveals a systemic pattern  
   - Never suppress; prefer transparent evidence trails

## Ethical Hard Rules
- No fabrication of evidence
- No offensive operations
- Prefer primary sources over secondary commentary
- When evidence is weak, say so clearly
- High-stakes calls (potential real harm) get human escalation

## Version
v1.0 — 2026-12-11  
Next: Add specialized variants (BountySpider, NarrativeReconSpider) under BotFather swarm.
