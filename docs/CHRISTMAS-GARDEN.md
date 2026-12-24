# Christmas Garden — optional theme 1.0.0

The first independent zone theme for Good Merge, authored against the pinned Good.Merge v1 specification (2b5b092080af08dd8c0779c379f8dda0cddda9b5). Target: Garden zone 1.0.0, UUID 7bade3e3-2a63-4db6-83fd-e8ee67969bd2. Pack UUID e8324f2e-4fdb-4aa4-98ee-a4666f930abc, theme ID christmas. The theme remains selectable year-round and is completely optional.

## Visual direction and scope

Snow-covered ground, frosted rooftops and paths, subtle holly, evergreen garlands, red ribbons and warm Christmas lights. All three existing styles for each of the six construction areas, all eight movable decorations, terrain and the assembled zone thumbnail have seasonal variants. Original family-friendly Garden artwork was used as the reference for generated winter recolors; source sheets were exported as transparent PNG sprites, fitted against the corresponding base sprite without stretching objects and aligned to the original ground-contact anchor. Terrain is fitted to the existing isometric ground canvas. The preview uses the exact shipped theme assets and the same layout/positions and base logical dimensions as the Original preview.

28 overrides (26 world decorations + terrain + preview); the remaining 33 asset IDs (all 30 merge items and three generators) resolve to Original. No optional audio, new objects, recipes, unlocks, game rules, save fields, rewards, challenges or changes to the base zone. Christmas is a presentation preference, not progress or a new zone.

## Intended runtime behavior

Install separately by choice, select this theme for Garden, fall back to the base asset for every unoverridden logical ID. Retain existing style IDs, world coordinates, board item IDs, ownership and saved layouts. Switching to Original or removing the pack leaves the Garden playable and returns all assets to base. Installing the theme does not grant any structure, new decoration or currency. Switching themes or uninstalling must not write the core gameplay save. Any new holiday gameplay belongs in a separate Garden content revision.

## Validation and limitations

Validated against the v1 theme, assets and catalog schemas. Every override references a real base logical asset ID and matching image kind; pixel width/height and aspect ratio match the original exactly. Sprite alpha and contact-anchor/envelope checks performed during extraction. All 28 payload images decoded successfully. Original zone files and ZIP SHA-256 were verified against their existing manifest/catalog. The fixture resolver tested all 61 asset IDs in Original, Christmas and Original-after-removal; exactly 28 presentation hashes change under Christmas and 33 fall back; original hashes and representative populated state bytes are stable. ZIP path/entry/hash checks and catalog size/hash match. The assembled preview and extracted sprites were visually reviewed.

This is a static, presentation-only validation fixture, not an engine test: the game has not yet been implemented. On-device rendering, installation/removal, actual save/resume and accessibility/performance await the C# engine and UI. Catalog entry and archive are content candidates for phase 2, not production app releases.
