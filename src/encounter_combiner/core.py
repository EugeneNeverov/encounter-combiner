from dataclasses import dataclass, field
from typing import List, Set, Dict, Optional, Any
import json
import random


@dataclass(frozen=True)
class MechanicBrick:
    id: str
    category: str
    name: str
    description: str
    complexity_cost: int
    tags: Set[str] = field(default_factory=set)
    conflicts_with: Set[str] = field(default_factory=set)
    synergizes_with: Set[str] = field(default_factory=set)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MechanicBrick":
        return cls(
            id=str(data["id"]),
            category=str(data["category"]),
            name=str(data["name"]),
            description=str(data.get("description", "")),
            complexity_cost=int(data.get("complexity_cost", 1)),
            tags=set(data.get("tags", [])),
            conflicts_with=set(data.get("conflicts_with", [])),
            synergizes_with=set(data.get("synergizes_with", [])),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "category": self.category,
            "name": self.name,
            "description": self.description,
            "complexity_cost": self.complexity_cost,
            "tags": sorted(self.tags),
            "conflicts_with": sorted(self.conflicts_with),
            "synergizes_with": sorted(self.synergizes_with),
        }


@dataclass
class GeneratedEncounter:
    seed: int
    bricks: List[MechanicBrick]
    total_complexity: int
    synergy_score: int

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seed": self.seed,
            "total_complexity": self.total_complexity,
            "synergy_score": self.synergy_score,
            "bricks": [b.to_dict() for b in self.bricks],
        }

    def summary(self) -> str:
        lines = [
            f"=== Seed #{self.seed} | Complexity: {self.total_complexity} | Synergy: +{self.synergy_score} ==="
        ]
        for b in self.bricks:
            lines.append(f"[{b.category.upper()}] {b.name}: {b.description}")
        return "\n".join(lines)


def load_catalog_json(filepath: str) -> List[MechanicBrick]:
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    items = data["bricks"] if isinstance(data, dict) and "bricks" in data else data
    return [MechanicBrick.from_dict(item) for item in items]


class MechanicCombiner:
    def __init__(self, library: List[MechanicBrick]) -> None:
        self.by_category: Dict[str, List[MechanicBrick]] = {}
        for brick in library:
            self.by_category.setdefault(brick.category, []).append(brick)

    def _is_compatible(self, candidate: MechanicBrick, selected: List[MechanicBrick]) -> bool:
        selected_tags = {tag for b in selected for tag in b.tags}
        if candidate.conflicts_with & selected_tags:
            return False
        for b in selected:
            if b.conflicts_with & candidate.tags:
                return False
        return True

    def _calc_synergy(self, selected: List[MechanicBrick]) -> int:
        all_tags = {tag for b in selected for tag in b.tags}
        score = 0
        for b in selected:
            score += len(b.synergizes_with & all_tags)
        return score

    def generate(
        self,
        required_categories: List[str],
        max_complexity: int = 10,
        min_synergy: int = 0,
        seed: Optional[int] = None,
        max_attempts: int = 300,
    ) -> Optional[GeneratedEncounter]:
        rng = random.Random(seed)
        actual_seed = seed if seed is not None else rng.randint(1, 10_000_000)
        rng.seed(actual_seed)

        for _ in range(max_attempts):
            selected: List[MechanicBrick] = []
            current_cost = 0
            valid = True

            for cat in required_categories:
                pool = self.by_category.get(cat, [])
                if not pool:
                    valid = False
                    break

                candidates = [
                    b for b in pool
                    if (current_cost + b.complexity_cost <= max_complexity)
                    and self._is_compatible(b, selected)
                ]
                if not candidates:
                    valid = False
                    break

                pick = rng.choice(candidates)
                selected.append(pick)
                current_cost += pick.complexity_cost

            if valid:
                synergy = self._calc_synergy(selected)
                if synergy >= min_synergy:
                    return GeneratedEncounter(
                        seed=actual_seed,
                        bricks=selected,
                        total_complexity=current_cost,
                        synergy_score=synergy,
                    )

        return None
