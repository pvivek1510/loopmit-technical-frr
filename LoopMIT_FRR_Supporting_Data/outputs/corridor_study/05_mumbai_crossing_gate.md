# Mumbai approach: land-mask and environmental gate

**Status:** screening flag, not a measured water-crossing width or a protected-area intersection determination. See `candidate_landmask_audit.json` and [report map](../../../LoopMIT_FRR_Overleaf_Expanded/mumbai_landmask_crossing.jpg); reproduce with `work/audit_candidate_landmask.py` and `work/render_coastal_gate.py`.

| Exploratory curve | Outside-land-mask interval from Mumbai city-centre anchor | Sampled interval length | Midpoint (°E, °N) |
|---|---:|---:|---|
| Western, exact waypoints | km 7.51–11.37 | 3.86 km | 72.95339, 19.03580 |
| Western, modest smoothing | km 8.22–11.32 | 3.11 km | 72.95773, 19.04402 |
| Inland, exact waypoints | km 7.55–11.23 | 3.68 km | 72.95398, 19.04199 |
| Inland, modest smoothing | km 7.54–13.18 | 5.64 km | 72.94707, 18.99991 |

The national analysis uses a 0.01° (~1 km) grid and a coarse India land mask. A flagged interval indicates that sampled points lie outside that mask. **It does not prove that the tube would cross open water for the listed length.** Coastlines, mudflats, mangroves, reclaimed land, bridges and island edges require finer mapping. All four flagged intervals are near the Mumbai-to-mainland transition; the map deliberately marks the actual off-mask samples in red.

## Protected-area evidence

The Government of India's [Thane Creek Flamingo Sanctuary Eco-Sensitive Zone notification](https://egazette.gov.in/WriteReadData/2021/230504.pdf#page=57) identifies the sanctuary, its 0–3.89 km variable ESZ, maps and boundary-coordinate tables. It describes the **Vashi Bridge as the sanctuary's southern boundary**. The flagged curve samples have latitudes roughly 18.985–19.046°N, but a latitude comparison is **not** a legal boundary test. We have not yet digitised the gazette polygon or checked an authoritative current cadastral boundary. Therefore, *no claim of sanctuary/ESZ intersection or avoidance is made*.

## Engineering consequence

Do not assign `surface` to this interval. Keep it as a **special crossing / unresolved** section pending a finer shoreline and hydrology layer, official sanctuary/ESZ polygon check, and specific bridge or tunnel concept. Also check tidal/marine conditions, foundations or ground treatment, navigational clearance, and environmental permissions before any feasibility claim. The rest of the route still needs river, settlement, protected-area and land screening; this report does not clear it.

## Terminal-area issue

These four curves still begin at the OSM Mumbai city point and terminate at the OSM Bengaluru city point. They are geometry-search examples, **not** BKC-to-Yelahanka alignments. The later run with mapped terminal-area anchors is documented in [note 06](06_terminal_and_crossing_screen.md). Exact parcels and access choices remain open.
