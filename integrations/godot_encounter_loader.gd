class_name EncounterLoader
extends RefCounted
## Loads encounters exported by encounter-combiner (Godot 4.x).
##
## Export with the CLI and save the output into your project:
##   encounter-combiner examples/roguelike_pack.json --engine godot > encounters.json
## Then load it:
##   var encounters := EncounterLoader.load_from_file("res://encounters.json")


## Returns one Dictionary per encounter, or an empty array if the file cannot be used.
static func load_from_file(path: String) -> Array[Dictionary]:
	var text := FileAccess.get_file_as_string(path)
	if text.is_empty():
		push_error("EncounterLoader: cannot read %s" % path)
		return []
	return parse(text)


## Accepts the list printed by the CLI and the single object that
## export_engine_encounter_json() writes.
static func parse(json_text: String) -> Array[Dictionary]:
	var encounters: Array[Dictionary] = []
	var data: Variant = JSON.parse_string(json_text)
	if data is Dictionary:
		data = [data]
	if not data is Array:
		push_error("EncounterLoader: expected a JSON object or array")
		return encounters

	for item: Variant in data:
		if item is Dictionary and item.has("modifiers"):
			encounters.append(_normalize(item))
	return encounters


static func has_tag(encounter: Dictionary, tag: String) -> bool:
	for modifier: Dictionary in encounter["modifiers"]:
		if tag in modifier["tags"]:
			return true
	return false


# Godot parses every JSON number as float, so whole-number fields are converted back to int.
static func _normalize(raw: Dictionary) -> Dictionary:
	var modifiers: Array[Dictionary] = []
	for modifier: Dictionary in raw["modifiers"]:
		(
			modifiers
			. append(
				{
					"id": str(modifier.get("id", "")),
					"category": str(modifier.get("category", "")),
					"name": str(modifier.get("name", "")),
					"cost": int(modifier.get("cost", 0)),
					"tags": PackedStringArray(modifier.get("tags", [])),
				}
			)
		)
	return {
		"seed": int(raw.get("seed", 0)),
		"total_complexity": int(raw.get("total_complexity", 0)),
		"synergy_score": int(raw.get("synergy_score", 0)),
		"modifiers": modifiers,
	}
