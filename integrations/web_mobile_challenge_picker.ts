// Client-side helper for Web/Mobile games or interactive challenge widgets
export interface EncounterModifier {
  id: string;
  category: string;
  name: string;
  cost: number;
  tags: string[];
}

export interface MobileWebEncounterPreset {
  target_platform: "mobile" | "web";
  recommended_session_sec: number;
  complexity_budget: number;
  encounter: {
    seed: number;
    total_complexity: number;
    synergy_score: number;
    bricks: EncounterModifier[];
  } | null;
}

export function formatChallengeBanner(preset: MobileWebEncounterPreset): string {
  if (!preset.encounter) {
    return "Standard quick session";
  }
  const titles = preset.encounter.bricks.map((b) => b.name).join(" + ");
  return `[${preset.target_platform.toUpperCase()} ~${preset.recommended_session_sec}s] ${titles}`;
}
