from typing import Any, Dict, List
import json
from .core import GeneratedEncounter, MechanicBrick, MechanicCombiner


def build_web_mobile_session_preset(
    catalog: List[MechanicBrick],
    target_platform: str = "mobile",
    seed: int = 101,
) -> Dict[str, Any]:
    """Generates a bite-sized encounter/challenge config tuned for short mobile/web sessions."""
    budget = 5 if target_platform in ("mobile", "web") else 9
    combiner = MechanicCombiner(catalog)
    encounter = combiner.generate(
        required_categories=["genre_core", "twist"],
        max_complexity=budget,
        seed=seed,
    )
    return {
        "target_platform": target_platform,
        "recommended_session_sec": 90 if target_platform == "mobile" else 180,
        "complexity_budget": budget,
        "encounter": encounter.to_dict() if encounter else None,
    }


def to_engine_encounter_payload(
    encounter: GeneratedEncounter,
    engine: str = "godot",
) -> Dict[str, Any]:
    """Transforms a GeneratedEncounter into an engine-friendly data structure."""
    engine_normalized = engine.lower()
    modifiers = [
        {
            "id": b.id,
            "category": b.category,
            "name": b.name,
            "cost": b.complexity_cost,
            "tags": sorted(b.tags),
        }
        for b in encounter.bricks
    ]

    if engine_normalized == "unity":
        return {
            "engine": "unity",
            "scriptable_object_type": "EncounterConfigSO",
            "seed": encounter.seed,
            "total_complexity": encounter.total_complexity,
            "synergy_score": encounter.synergy_score,
            "modifiers": modifiers,
        }
    if engine_normalized == "unreal":
        return {
            "engine": "unreal",
            "data_asset_class": "UPrimaryDataAsset_EncounterSpec",
            "seed": encounter.seed,
            "total_complexity": encounter.total_complexity,
            "synergy_score": encounter.synergy_score,
            "modifiers": modifiers,
        }
    return {
        "engine": "godot",
        "resource_type": "EncounterResource.tres",
        "seed": encounter.seed,
        "total_complexity": encounter.total_complexity,
        "synergy_score": encounter.synergy_score,
        "modifiers": modifiers,
    }


def export_engine_encounter_json(
    encounter: GeneratedEncounter,
    filepath: str,
    engine: str = "godot",
) -> None:
    payload = to_engine_encounter_payload(encounter, engine=engine)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
