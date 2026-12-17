import unittest
from encounter_combiner import (
    MechanicBrick,
    MechanicCombiner,
    build_web_mobile_session_preset,
    to_engine_encounter_payload,
)


class TestMechanicCombiner(unittest.TestCase):
    def test_conflict_and_synergy_resolution(self):
        bricks = [
            MechanicBrick("c1", "core", "TurnBased", "Desc", 2, {"turn_based"}, synergizes_with={"destructible"}),
            MechanicBrick("c2", "core", "Realtime", "Desc", 2, {"realtime"}, conflicts_with={"turn_based"}),
            MechanicBrick("e1", "env", "Destructible", "Desc", 2, {"destructible"}),
            MechanicBrick("t1", "twist", "TimeDebt", "Desc", 2, {"turn_based"}, conflicts_with={"realtime"}),
        ]
        combiner = MechanicCombiner(bricks)
        enc = combiner.generate(["core", "env", "twist"], max_complexity=8, seed=42)
        self.assertIsNotNone(enc)
        self.assertEqual(enc.bricks[0].id, "c1")
        self.assertEqual(enc.synergy_score, 1)

    def test_mobile_web_and_engine_adapters(self):
        bricks = [
            MechanicBrick("c1", "genre_core", "QuickLoop", "Fast round", 2, {"fast"}),
            MechanicBrick("t1", "twist", "Timer", "60s clock", 2, {"timer"}),
        ]
        preset = build_web_mobile_session_preset(bricks, target_platform="mobile", seed=7)
        self.assertEqual(preset["complexity_budget"], 5)
        self.assertIsNotNone(preset["encounter"])

        combiner = MechanicCombiner(bricks)
        enc = combiner.generate(["genre_core", "twist"], max_complexity=5, seed=7)
        godot_payload = to_engine_encounter_payload(enc, engine="godot")
        unity_payload = to_engine_encounter_payload(enc, engine="unity")
        unreal_payload = to_engine_encounter_payload(enc, engine="unreal")
        self.assertEqual(godot_payload["engine"], "godot")
        self.assertEqual(unity_payload["engine"], "unity")
        self.assertEqual(unreal_payload["engine"], "unreal")


if __name__ == "__main__":
    unittest.main()
