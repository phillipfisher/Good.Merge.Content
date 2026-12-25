# Good.Merge.Content

Official content for Good Merge, a completely free, ad-free, family-friendly offline-first merge and decorating game.

The engine repository [Good.Merge](https://github.com/phillipfisher/Good.Merge) owns the authoritative format specifications and schemas. This repository owns the content.

## Zone 01 — The Garden

![Garden assembled from the actual packaged sprites](zones/garden/assets/environment/preview.png)

- [Package](packages/garden-1.0.0.goodmerge)
- [Zone source](zones/garden)
- [Design and validation report](docs/GARDEN.md)
- [Content catalog](catalog.json)

Protocol baseline pinned to [Good.Merge commit 2b5b092](https://github.com/phillipfisher/Good.Merge/tree/2b5b092080af08dd8c0779c379f8dda0cddda9b5). This is the first content candidate, not a claim of successful gameplay in an existing application; engine and full runtime validator remain future work. No theme is required or included in the base zone archive. All included game art was generated specifically for Good Merge and mechanically exported as transparent PNG sprites. The preview is composed from the actual packaged sprites, not a separately invented scene.

## Optional theme — Christmas Garden

[Theme package](packages/garden-christmas-1.0.0.goodmergetheme) · [Source](themes/garden/christmas) · [Design and validation report](docs/CHRISTMAS-GARDEN.md)

| Original Garden | Christmas Garden |
| --- | --- |
| ![Original Garden assembled preview](zones/garden/assets/environment/preview.png) | ![Christmas Garden assembled preview](themes/garden/christmas/assets/environment/preview.png) |

Same zone, same structures and placement, same gameplay; the Christmas asset pack is independently downloadable and removable. The base archive is unchanged. All 33 merge-board item and generator appearances fall back to the base zone. This is a pre-engine content candidate, not an app release.

## Zone 02 — Willowbrook Farm

![Willowbrook Farm assembled from the actual packaged sprites](zones/willowbrook-farm/assets/environment/preview.png)

- [Candidate package](packages/willowbrook-farm-1.0.0.goodmerge)
- [Zone source](zones/willowbrook-farm)
- [Design, pacing and validation report](docs/WILLOWBROOK-FARM.md)

An independent new zone unlocked after first completing the Garden. Eight main projects, four generators, a new orchard/grain/dairy/timber economy, 24 interchangeable fixed styles and 12 buildable movable decorations. No shared gameplay inventory or dependency on Garden assets. This candidate is awaiting the pinned actual engine checks; the download catalog remains unchanged until publication.
