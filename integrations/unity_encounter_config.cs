using System;
using System.Collections.Generic;
using UnityEngine;

namespace EncounterCombiner
{
    [Serializable]
    public struct EncounterModifierDto
    {
        public string id;
        public string category;
        public string name;
        public int cost;
        public string[] tags;
    }

    [Serializable]
    public class EncounterPayloadDto
    {
        public string engine;
        public string scriptable_object_type;
        public int seed;
        public int total_complexity;
        public int synergy_score;
        public List<EncounterModifierDto> modifiers;
    }

    public static class EncounterJsonImporter
    {
        public static EncounterPayloadDto FromJson(string jsonText)
        {
            return JsonUtility.FromJson<EncounterPayloadDto>(jsonText);
        }
    }
}
