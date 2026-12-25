# Zone 02 — Willowbrook Farm

Content version 1.0.0; stable UUID `39c1af87-c50a-43a2-a9b5-ba4bbbc071ba`. Authored against the working Good.Merge engine at [d0f1877](https://github.com/phillipfisher/Good.Merge/tree/d0f187716598f172ff172c4e7a5e375cf3a3a6f2). Wire format v2 (select mirror-safe square-footprint decorations can be flipped). Catalog unlock prerequisite: The Garden (`7bade3e3-2a63-4db6-83fd-e8ee67969bd2`). Garden saves and packages remain unchanged.

![Actual assembled farm preview](../zones/willowbrook-farm/assets/environment/preview.png)

## Main progression
| Project | Three permanent styles | Unlock |
| --- | --- | --- |
| Plant the orchard | Apple, pear, plum | Timber supplies |
| Build a timber workshop | Lumber yard, carpentry shop, stone sawmill | Grain basket |
| Sow the fields | Wheat, corn, mixed | 6 storage slots |
| Raise a barn | Red, timber, stone | Dairy supplies, 4 more storage slots |
| Open the dairy | Blue-roof cottage, rustic shed, whitewashed dairy | Movable decorations (picnic table after bakery) |
| Build a mill | Stone windmill, red windmill, waterwheel mill | Bakery |
| Open a farm bakery | Brick, thatched, cottage | Market |
| Open the farmers market | Red pavilion, canvas stalls, stone hall | Main completion |

No hard gates involving repeat orders, achievements, real time, paid currency or network. After completion, continue gathering, choosing alternate styles, building new decoration instances and arranging layouts indefinitely.

## Content
- 6×6 board, four unlimited generators: orchard seedbox, timber supplies, grain basket, dairy supplies. Initially one generator, two fruit pips and one sapling.
- 36 new merge items and 28 recipes. Fruit splits to apples/pears/plums (45:35:20), grain splits to wheat/corn (55:45), dairy splits to butter/cheese (55:45). Generators use 80:20 first/second-tier odds. Focused fruit branch guarantees after four misses; grain and dairy after three. Timber is deterministic. Four cross-chain crafted goods: fence, fruit pie, cornbread, market hamper.
- 24 fixed styles, 12 free-placement decoration types (farm bench, wishing well, hay, scarecrow, cart, henhouse, sunflower barrel, fence, trough, wheel, picnic table and beehive).
- 7 repeatable orders, 10 permanent mastery challenges, 10 eventual storage slots.
- 24×24 isometric world, 8 fixed slots and four separately authored free areas. Logical tiles 128×64; transparent sprites use actual logical sizes and ground contact anchors. Preview composed from exact packaged assets, in the same front-point order as the renderer, including representative optional objects.
- 78 original transparent assets: 36 item icons, 4 generators, 36 decorations, terrain and preview. Original cohesive country-farm style; no third-party game graphics or external dependencies. No theme or audio included.

## Pacing and verification

Matched planner comparison, 500 random style routes per zone (same planner and seed schedule; separate formula and RNG stream from the production engine):

| Measure | Garden | Willowbrook Farm |
| --- | ---: | ---: |
| Median generator taps | 144 | 183 |
| Median merges | 120 | 152 |
| Main projects | 6 | 8 |

About 27% more generator taps and merge actions in this synthetic model, not a promise of elapsed play time. The intent is a little longer and more varied, rather than grinding through huge material quantities.

The source schema, manifest hashes, archive integrity, IDs, every unordered pair for recipe ambiguity, all project-style reachability at their own unlock stage, all placement rectangles and PNG sizes/transparency were checked offline. All actual cropped sprite sheets and the assembled preview were visually reviewed. The optional inventory planner uses weighted outcomes, focused branch guarantees, unique inventory consumption, incremental delivery, and finite board+storage capacity; it is not the C# engine nor a UI playtest.

The exhaustive local inventory planner also completed all **6,561** style combinations (generator taps median 183, range 131–271; merges median 151, range 112–215; max board+storage occupancy 46, maximum recycled 11). A separate run delivered every style, movable decoration and order template after main completion.

The [production validator workflow](https://github.com/phillipfisher/Good.Merge.Content/actions/runs/51722807113) passed on the exact candidate commit `91e5dccd1989016dae0b1505e3da582d8652f024`. The actual pinned C# CLI validated the source folder and archive, completed 200 of 200 seeded playthroughs for each package, and generated and validated a save with all eight farm projects complete and 12 decorations placed.

| Real engine measure | Garden | Willowbrook Farm |
| --- | ---: | ---: |
| Completed runs | 200/200 | 200/200 |
| Generator taps (median; range) | 145; 109–218 | 184; 139–255 |
| Merges (median; range) | 123; 93–173 | 153; 119–208 |
| Recycled (median; range) | 0; 0–2 | 0; 0–0 |
| Peak board occupancy (median; range) | 21; 11–36 | 24; 12–36 |

This gives about **27% more generator taps and 24% more merges** in the actual engine. The downloadable catalog uses format v2 to expose the real preview, while retaining Garden and Christmas metadata and bytes. Device touch interaction, platform performance and elapsed human playtime still require playtesting. No engine changes were made.

## Reproducibility

The final authored sprite PNGs are source assets in the zone directory. The generated source sheets were mechanically cropped and normalized to transparent individual sprites; the preview uses those sprites, not an independently generated scene. `tools/author-willowbrook.py` reproduces all declarative definitions, `tools/package-willowbrook.py` builds the deterministic ZIP and manifest, and `tools/check-zone.py` validates source schemas and runs a synthetic planner. The canonical engine CLI remains the authority for runtime semantics. Stable content IDs and costs must not be changed after publication without following the compatibility rules.
