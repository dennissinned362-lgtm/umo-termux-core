# Scavenger — Spectral / Flash Capture Matrix (rough)

Support layer, not absolute ID. Multi-flash, negative/invert, morphology.

## Light behavior
- High RI → hard metallic/wet-glass specular under flash
- Body color absorption still present in rough (e.g. yellow path)
- Negative/invert can pop trigons, ridges, absorption edges
- Spectral cues vote; morphology + thermal dig priority decide

## Codes
SPECULAR_METALLIC, ABSORB_TINT_YELLOW, ABSORB_TINT_OTHER, NEG_RELIEF_POP, SOFT_SCATTER

Never replace never_thermal_alone or QZ_STACK reject.
