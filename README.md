# encounter-combiner (v0.2.0)

Zero-dependency **Procedural Mechanic & Encounter Combiner** with **Web/Mobile session presets** and export/integration templates for **Unreal, Godot, and Unity**.

## What's New in v0.2.0
- **Web & Mobile Presets (`--mobile-web-preset mobile|web`):** Tighter complexity budgets and short-session metadata (`recommended_session_sec`) plus TypeScript helper (`integrations/web_mobile_challenge_picker.ts`).
- **Engine Payloads & Starter Loaders (`--engine godot|unity|unreal`):** Structured encounter payloads plus starter files for Godot (`godot_encounter_loader.gd`), Unity (`unity_encounter_config.cs`), and Unreal (`unreal_encounter_spec.h`).

## Quickstart

```bash
pip install -e .
encounter-combiner examples/classic_90s_pack.json --mobile-web-preset mobile --seed 42
encounter-combiner examples/classic_90s_pack.json --engine godot --seed 42
```
