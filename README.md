# encounter-combiner (v0.2.0)

Zero-dependency **Procedural Mechanic & Encounter Combiner** with **Web/Mobile session presets** and export/integration templates for **Unreal, Godot, and Unity**.

## Features
- **Web & Mobile Presets (--mobile-web-preset mobile|web):** Tighter complexity budgets and short-session metadata (`recommended_session_sec`) plus TypeScript helper (integrations/web_mobile_challenge_picker.ts).
- **Engine Payloads & Starter Loaders (--engine godot|unity|unreal):** Structured encounter payloads plus starter files for Godot (godot_encounter_loader.gd), Unity (unity_encounter_config.cs), and Unreal (unreal_encounter_spec.h).
- **Ready-to-Use JSON Packs (examples/):**
  - classic_90s_pack.json — classic 90s/2000s mechanics mashups.
  - `roguelike_pack.json` — arena, stealth, hazard, and curse modifiers for roguelike rooms.
  - mobile_hypercasual_pack.json — bite-sized loops tuned for 60–90s mobile/web sessions.

## Quickstart

```bash
pip install -e .
encounter-combiner examples/classic_90s_pack.json --mobile-web-preset mobile --seed 42
encounter-combiner examples/classic_90s_pack.json --engine godot --seed 42
```

## Using Additional Packs

```bash
# Roguelike encounter formatted for Godot
encounter-combiner examples/roguelike_pack.json --engine godot --seed 12

# Mobile hypercasual quick-session preset
encounter-combiner examples/mobile_hypercasual_pack.json --mobile-web-preset mobile --seed 7
```

## Support

If encounter-combiner is useful to you, you can support my work on [Ko-fi](https://ko-fi.com/yevgeniy).

## License
MIT
