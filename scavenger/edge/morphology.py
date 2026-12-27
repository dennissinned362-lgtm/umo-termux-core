"""
Scavenger AR Edge — morphology flags and weights (moissanite-purged).
Nodules, spikes, frost, glassy-ice, trigons = strong giveaways.
IR bounce codes live here so one vocabulary feeds scoring + overlay.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import List, Set


class MorphFlag(str, Enum):
    # Diamond-leaning surface sculpture
    TRIGON_MICRO = "TRIGON_MICRO"
    HILLOCK_NODULE = "HILLOCK_NODULE"
    FROST_PIMPLE = "FROST_PIMPLE"
    MICRO_SPIKE = "MICRO_SPIKE"
    STEP_WAVE_RELIEF = "STEP_WAVE_RELIEF"
    GLASSY_ICE_SPECULAR = "GLASSY_ICE_SPECULAR"

    # IR / spectral support (still morphology vocabulary for logging)
    STRONG_IR_BOUNCE = "STRONG_IR_BOUNCE"
    WEAK_IR_BOUNCE = "WEAK_IR_BOUNCE"
    SPECULAR_METALLIC = "SPECULAR_METALLIC"

    # Reject-leaning
    QZ_STACK = "QZ_STACK"
    MACRO_FRAC_TRI = "MACRO_FRAC_TRI"
    LOW_SPECULAR = "LOW_SPECULAR"
    SOFT_SCATTER = "SOFT_SCATTER"
    THERMAL_ONLY_NO_MORPH = "THERMAL_ONLY_NO_MORPH"
    WARM_MATRIX = "WARM_MATRIX"


POSITIVE_WEIGHTS = {
    MorphFlag.TRIGON_MICRO: 2.5,
    MorphFlag.HILLOCK_NODULE: 2.0,
    MorphFlag.FROST_PIMPLE: 1.8,
    MorphFlag.MICRO_SPIKE: 1.6,
    MorphFlag.STEP_WAVE_RELIEF: 1.4,
    MorphFlag.GLASSY_ICE_SPECULAR: 2.2,
    MorphFlag.STRONG_IR_BOUNCE: 1.2,
    MorphFlag.SPECULAR_METALLIC: 1.0,
}

NEGATIVE_WEIGHTS = {
    MorphFlag.QZ_STACK: -3.0,
    MorphFlag.MACRO_FRAC_TRI: -2.0,
    MorphFlag.LOW_SPECULAR: -1.5,
    MorphFlag.SOFT_SCATTER: -2.0,
    MorphFlag.WEAK_IR_BOUNCE: -1.0,
    MorphFlag.THERMAL_ONLY_NO_MORPH: -2.0,
    MorphFlag.WARM_MATRIX: -1.5,
}


@dataclass
class MorphologyScore:
    flags: Set[MorphFlag] = field(default_factory=set)
    raw_score: float = 0.0
    notes: List[str] = field(default_factory=list)

    def compute(self) -> float:
        s = 0.0
        for f in self.flags:
            if f in POSITIVE_WEIGHTS:
                s += POSITIVE_WEIGHTS[f]
            if f in NEGATIVE_WEIGHTS:
                s += NEGATIVE_WEIGHTS[f]
        self.raw_score = s
        return s


def score_flags(flag_names: List[str]) -> MorphologyScore:
    ms = MorphologyScore()
    for name in flag_names:
        # Ignore legacy banned flag names if they appear in old logs
        if name in ("THERMAL_ONLY_MOISS_RISK", "MOISS_RISK"):
            name = "THERMAL_ONLY_NO_MORPH"
        try:
            ms.flags.add(MorphFlag(name))
        except ValueError:
            ms.notes.append(f"unknown_flag:{name}")
    ms.compute()
    giveaways = {
        MorphFlag.HILLOCK_NODULE,
        MorphFlag.MICRO_SPIKE,
        MorphFlag.FROST_PIMPLE,
        MorphFlag.GLASSY_ICE_SPECULAR,
        MorphFlag.TRIGON_MICRO,
    }
    hit = ms.flags & giveaways
    if len(hit) >= 2 and MorphFlag.QZ_STACK not in ms.flags:
        ms.notes.append("multi_giveaway_cluster")
        ms.raw_score += 1.0
    return ms
