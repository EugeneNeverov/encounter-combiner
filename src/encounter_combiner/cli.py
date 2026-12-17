import argparse
import json
import sys
from .adapters import build_web_mobile_session_preset, to_engine_encounter_payload
from .core import MechanicCombiner, load_catalog_json


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="encounter-combiner",
        description="Generate constraint-checked game mechanic combinations or encounters.",
    )
    parser.add_argument("catalog", help="Path to JSON mechanic catalog")
    parser.add_argument(
        "--categories",
        nargs="+",
        default=["genre_core", "environment", "twist"],
        help="Required categories in order",
    )
    parser.add_argument("--max-complexity", type=int, default=10, help="Maximum total complexity budget")
    parser.add_argument("--min-synergy", type=int, default=0, help="Minimum required synergy score")
    parser.add_argument("--seed", type=int, default=None, help="Deterministic RNG seed")
    parser.add_argument("--count", type=int, default=1, help="Number of combinations to generate")
    parser.add_argument(
        "--engine",
        choices=["none", "unity", "godot", "unreal"],
        default="none",
        help="Format output for a specific game engine",
    )
    parser.add_argument(
        "--mobile-web-preset",
        choices=["none", "mobile", "web"],
        default="none",
        help="Generate bite-sized encounter preset for mobile or web",
    )
    parser.add_argument("--json", action="store_true", help="Output as JSON instead of readable text")

    args = parser.parse_args(argv)
    try:
        bricks = load_catalog_json(args.catalog)
    except Exception as exc:
        print(f"Error loading catalog: {exc}", file=sys.stderr)
        return 1

    if args.mobile_web_preset != "none":
        preset = build_web_mobile_session_preset(
            bricks,
            target_platform=args.mobile_web_preset,
            seed=args.seed if args.seed is not None else 101,
        )
        print(json.dumps(preset, indent=2, ensure_ascii=False))
        return 0

    combiner = MechanicCombiner(bricks)
    results = []
    for i in range(args.count):
        run_seed = (args.seed + i) if args.seed is not None else None
        enc = combiner.generate(
            required_categories=args.categories,
            max_complexity=args.max_complexity,
            min_synergy=args.min_synergy,
            seed=run_seed,
        )
        if enc:
            results.append(enc)

    if not results:
        print("No valid combination found within constraints.", file=sys.stderr)
        return 2

    if args.engine != "none":
        formatted = [to_engine_encounter_payload(r, engine=args.engine) for r in results]
        print(json.dumps(formatted, indent=2, ensure_ascii=False))
        return 0

    if args.json:
        print(json.dumps([r.to_dict() for r in results], indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(r.summary())
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
