# Zone 01: The Garden — 1.0.0 candidate

The first independently playable zone definition, assembled against the engine's pre-release v1 contract. Zone UUID `7bade3e3-2a63-4db6-83fd-e8ee67969bd2` is permanent.

## Content inventory

- 6×6 board, two flower seeds, one seedling and seed generator at start.
- 3 permanent generators. Each emits base and second-tier items with weights 80:20.
- 30 mergeable items, 23 recipes: predictable upgrades, two weighted branch points (45/35/20) and three cross-chain combinations. Five misses guarantee the sixth eligible focused output.
- 6 sequential construction projects, 18 permanent construction styles (3 each), 8 repeat-build movable decorations.
- 5 repeatable order templates (eligible after the listed project), 8 permanent mastery challenges.
- 20×20 isometric world; six fixed slots, three free-placement areas. Storage reward adds six slots on first greenhouse completion.
- 61 original PNG assets: 30 items, 3 generators, 26 decoration sprites, terrain, assembled preview. English localization included. No audio, theme, network or other zone dependency.

## Development progression

| Stage | Styles | Unlock |
|---|---|---|
| Flower beds | Tulip, sunflower, rose | Supply crate |
| Garden paths | Cobblestone, boardwalk, floral | Vegetable seed basket |
| Vegetable patch | Raised beds, tomato, pumpkin | Optional orders |
| Greenhouse | Victorian, rustic, modern | Six storage slots |
| Fountain | Classic, rock waterfall, zen | Eight movable decorations |
| Pavilion | Gazebo, pergola, picnic shelter | Main zone complete |

Completed structures remain on the world; build another style and it remains permanently owned. Free placement copies are per-instance. All 18 main styles and 8 extras are attainable after zone completion. The catalog contains only Garden; a separate future Farm entry may depend on Garden.

## Visual implementation notes

The preview is an actual composition of the shipped transparent sprites. World projection uses 128×64 logical tiles; top-of-terrain center is the grid origin. World coordinate projection: x_screen = (x−y)×64, y_screen = (x+y)×32, then offset by top-of-terrain center. Sprite anchors map to the front ground-contact corner of the occupied rectangle; draw in increasing front x+y. Terrain is beveled and includes a small vertical skirt below its top diamond. Asset records include dimensions and normalized anchors; visual alignment must be verified using the eventual engine. The original generated sheets were reviewed; individual sprites were extracted and resized with transparent margins; previews are composed without generation of extra fake scenery.

## Changes from earlier conversational proposals

Renovation is available after completing each individual structure, rather than globally gated after vegetable patch, consistent with v1. Optional orders use current prerequisites; the next zone is not yet authored. V1 challenge conditions cannot express distinct decoration ownership sets or a generator-origin-constrained order, so the eight challenges use supported item/recipe discovery and filtered counters. The fountain and greenhouse challenges target the classic and Victorian styles; the player remains free to choose a different main style and renovate later. Full mastery collecting is still represented by permanent ownership/discovery data. No requirement to finish challenges before zone completion. Construction costs match the prior six-stage proposal; the 45–90 minute desired pacing remains unverified.

## Validation scope

A headless content planner tests recipe uniqueness over all unordered item pairs, stage-by-stage type reachability and all 729 main style combinations using weighted generation/branch outcomes, reserved order ingredients and optional recycling/storage. All routes completed. Across these synthetic runs, generator taps ranged 97–234 (median 145) and merges 83–187 (median 122); max combined board and storage occupancy 39, max recycled items 3. All 26 decoration requirements and all 5 optional order templates were delivered after completion in a separate simulated run. This is a planner-based smoke test, not actual touch gameplay, timing, UI, save/resume, or a production semantic validator. There is no C# application yet.

JSON schemas validated against pinned Good.Merge v1; all references and SHA-256 checks verified. The user-facing artwork and actual assembled preview were visually inspected; final engine alignment and mobile/desktop performance await implementation. No final production acceptance is claimed.
