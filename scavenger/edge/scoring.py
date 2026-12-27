"""
Scavenger AR Edge — fusion scoring (offline / Termux safe).
Thermal prioritizes dig. Morphology + IR bounce + optional electro/spectral decide keep/reject.
Never thermal alone for identity. Moissanite risk path removed.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
import json
import time

from morphology import score_flags, MorphFlag


class Decision(str, Enum):
    KEEP = "KEEP"
    BORDERLINE = "BORDERLINE"
    DUMP = "DUMP"
    DIG_PRIORITY = "DIG_PRIORITY"


@dataclass
class ThermalReading:
    cool_score: float
    ambient_ok: bool = True
    sun_exposed: bool = True
    proximity_ok: bool = True


@dataclass
class IRReading:
    bounce_strength: float = 0.5  # 0..1
    proximity_ok: bool = True
    refract_anomaly: bool = False


@dataclass
class SpecimenInput:
    specimen_id: str
    thermal: Optional[ThermalReading] = None
    ir: Optional[IRReading] = None
    morph_flags: List[str] = field(default_factory=list)
    electro_conductive: Optional[bool] = None
    spectral_hardness: Optional[float] = None  # 0..1 spectrometer / flash proxy
    size_mm: Optional[float] = None
    notes: str = ""


@dataclass
class FusionResult:
    specimen_id: str
    decision: Decision
    confidence: float
    morph_score: float
    thermal_cool: Optional[float]
    ir_bounce: Optional[float]
    reasons: List[str]
    keep_codes: List[str]
    reject_codes: List[str]
    timestamp: float


MORPH_KEEP = 3.5
MORPH_BORDER = 1.5
THERMAL_DIG = 0.55
THERMAL_STRONG = 0.75
IR_STRONG = 0.65
IR_WEAK = 0.25


def fuse(specimen: SpecimenInput) -> FusionResult:
    reasons: List[str] = []
    keep_codes: List[str] = []
    reject_codes: List[str] = []

    flags = list(specimen.morph_flags)

    # IR first-class
    ir_bounce = None
    if specimen.ir is not None:
        ir_bounce = max(0.0, min(1.0, specimen.ir.bounce_strength))
        if not specimen.ir.proximity_ok:
            reasons.append("proximity_gate_failed")
        if specimen.ir.refract_anomaly:
            reasons.append("ir_refract_anomaly")
        if ir_bounce >= IR_STRONG:
            flags.append(MorphFlag.STRONG_IR_BOUNCE.value)
        elif ir_bounce <= IR_WEAK:
            flags.append(MorphFlag.WEAK_IR_BOUNCE.value)

    # Spectral support vote
    if specimen.spectral_hardness is not None and specimen.spectral_hardness >= 0.7:
        flags.append(MorphFlag.SPECULAR_METALLIC.value)
        reasons.append("spectral_hard_specular")

    morph = score_flags(flags)
    morph_score = morph.raw_score
    reasons.extend(morph.notes)

    thermal_cool = None
    if specimen.thermal is not None:
        thermal_cool = max(0.0, min(1.0, specimen.thermal.cool_score))
        if not specimen.thermal.ambient_ok:
            reasons.append("ambient_baseline_weak")
        if not specimen.thermal.proximity_ok:
            reasons.append("proximity_gate_failed")

    decision = Decision.DUMP
    confidence = 0.3

    has_qz = MorphFlag.QZ_STACK.value in flags or MorphFlag.QZ_STACK in morph.flags

    if has_qz:
        decision = Decision.DUMP
        reject_codes.append("QZ_STACK")
        confidence = 0.85
        reasons.append("quartz_stack_texture")
    elif morph_score >= MORPH_KEEP:
        decision = Decision.KEEP
        confidence = min(0.95, 0.55 + morph_score * 0.08)
        for f in morph.flags:
            if f.value in (
                "TRIGON_MICRO", "HILLOCK_NODULE", "FROST_PIMPLE", "MICRO_SPIKE",
                "GLASSY_ICE_SPECULAR", "STEP_WAVE_RELIEF", "STRONG_IR_BOUNCE",
                "SPECULAR_METALLIC",
            ):
                keep_codes.append(f.value)
        if thermal_cool is not None and thermal_cool >= THERMAL_STRONG:
            keep_codes.append("FAST_THERMAL")
            confidence = min(0.98, confidence + 0.05)
            reasons.append("thermal_supports_morph")
        reasons.append("morphology_keep_threshold")
    elif morph_score >= MORPH_BORDER:
        decision = Decision.BORDERLINE
        confidence = 0.5 + morph_score * 0.05
        reasons.append("borderline_morph")
        if thermal_cool is not None and thermal_cool >= THERMAL_STRONG:
            reasons.append("strong_thermal_with_weak_morph")
            confidence += 0.08
    else:
        decision = Decision.DUMP
        reject_codes.append("LOW_MORPH")
        if thermal_cool is not None and thermal_cool >= THERMAL_STRONG and morph_score < 1.0:
            reject_codes.append("THERMAL_ONLY_NO_MORPH")
            reasons.append("cool_thermal_without_morph_or_ir_support")
            confidence = 0.7
        else:
            confidence = 0.6
            reasons.append("insufficient_positive_morph")

    if specimen.electro_conductive is True and decision != Decision.KEEP:
        keep_codes.append("ELECTRO_CONDUCTIVE")
        reasons.append("electro_metal_path")
        if decision == Decision.DUMP:
            decision = Decision.BORDERLINE
            confidence = max(confidence, 0.55)

    if specimen.size_mm is not None and specimen.size_mm >= 8.0:
        keep_codes.append("SIZE_OUTLIER")
        reasons.append(f"size_mm={specimen.size_mm}")

    return FusionResult(
        specimen_id=specimen.specimen_id,
        decision=decision,
        confidence=round(confidence, 3),
        morph_score=round(morph_score, 3),
        thermal_cool=thermal_cool,
        ir_bounce=ir_bounce,
        reasons=reasons,
        keep_codes=list(dict.fromkeys(keep_codes)),
        reject_codes=list(dict.fromkeys(reject_codes)),
        timestamp=time.time(),
    )


def dig_priority(thermal: ThermalReading, ir: Optional[IRReading] = None) -> Decision:
    if not thermal.proximity_ok or not thermal.ambient_ok:
        return Decision.DUMP
    if ir is not None and not ir.proximity_ok:
        return Decision.DUMP
    if thermal.cool_score >= THERMAL_DIG and thermal.sun_exposed:
        return Decision.DIG_PRIORITY
    return Decision.DUMP


def result_to_dict(r: FusionResult) -> Dict[str, Any]:
    return {
        "specimen_id": r.specimen_id,
        "decision": r.decision.value,
        "confidence": r.confidence,
        "morph_score": r.morph_score,
        "thermal_cool": r.thermal_cool,
        "ir_bounce": r.ir_bounce,
        "reasons": r.reasons,
        "keep_codes": r.keep_codes,
        "reject_codes": r.reject_codes,
        "timestamp": r.timestamp,
    }


if __name__ == "__main__":
    s1 = SpecimenInput(
        specimen_id="demo-ice-nodule",
        thermal=ThermalReading(cool_score=0.82, sun_exposed=True),
        ir=IRReading(bounce_strength=0.75, proximity_ok=True),
        morph_flags=[
            "GLASSY_ICE_SPECULAR",
            "HILLOCK_NODULE",
            "TRIGON_MICRO",
            "MICRO_SPIKE",
        ],
        spectral_hardness=0.85,
        size_mm=6.2,
    )
    s2 = SpecimenInput(
        specimen_id="demo-thermal-only",
        thermal=ThermalReading(cool_score=0.9),
        ir=IRReading(bounce_strength=0.15),
        morph_flags=[],
    )
    s3 = SpecimenInput(
        specimen_id="demo-qz",
        thermal=ThermalReading(cool_score=0.3),
        morph_flags=["QZ_STACK", "SOFT_SCATTER"],
    )
    for s in (s1, s2, s3):
        print(json.dumps(result_to_dict(fuse(s)), indent=2))
