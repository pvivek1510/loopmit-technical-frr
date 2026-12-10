# Ghat construction evidence gate

> **Updated after the native DEM audit:** the 1 km mixed-profile solution mentioned below fails a finer elevation check. Read `14_native_resolution_ghat_audit.md` and `15_ghat_route_alternative_screen.md` for the current geometric conclusion.

**Status:** geographic and documentary check of the exploratory km 45–75 Ghat sections. This page records what can be defended now and what must remain unresolved before selecting a construction type.

## Where the modeled sections are

The western search spine runs approximately from 73.256°E, 18.944°N at km 45 to 73.511°E, 18.828°N at km 75. The inland spine runs from about 73.246°E, 18.926°N to 73.476°E, 18.772°N. These are spline coordinates derived from broad waypoint choices, not a surveyed alignment or land parcel. The covered-ground flags from `10_continuous_mixed_ghat.md` lie within this box.

We extracted `railway=rail` ways from the local Geofabrik western-zone OpenStreetMap extract and compared selected spine points with mapped rail nodes. Approximate nearest-node distances range from **2.27 to 9.46 km** at the selected western points and **0.06 to 5.27 km** at the inland points. The inland spine comes close to mapped rail around km 55 and 60, then diverges. This is a location comparison only: node distance is not a right-of-way or engineering clearance test, and OSM mapping may be incomplete.

The original map is a legacy plotting output. The retained nearest-node coordinates and distances are in `ghat_osm_rail_proximity.json`.

The reproducible extraction is `work/audit_ghat_osm_rail.py`; exact selected coordinates and distances are in `ghat_osm_rail_proximity.json`.

## Public evidence relevant to construction

- [MRVC's Panvel–Karjat executive summary](https://mrvc.indianrailways.gov.in/uploads/1_%20MRVC-PK-Ex%20Sum-261017MG%28JP%29%20-%20Modified.pdf) describes a 29.5 km railway project with three proposed tunnels and multiple bridges. It also discusses Morbe Dam proximity and tunnel construction concerns. This establishes a **regional precedent for mixed works**, not ground conditions on either exploratory Hyperloop line.
- [MRVC's 2023–24 annual report](https://mrvc.indianrailways.gov.in/uploads/MRVC%20AR%202023-24%20%5BBilingual%5D%281%29.pdf) reports later tunnel lengths and construction progress. The quantities differ from the earlier executive summary because they refer to different project stages. Neither set should be copied into our design.
- [MRVC's social impact summary](https://mrvc.indianrailways.gov.in/works/uploads/File/2.Draft%20Social%20Impact%20Summary%20of%20Panvel%20-%20Karjat%20%20Section-final.pdf) says the railway alignment was revised for technical feasibility around its yard and tunnels and identifies private, government, and forest land requirements. Its land quantities belong to that railway project, not our line.
- [MMRDA's Matheran Eco-Sensitive Zone regional-plan page](https://mmrda.maharashtra.gov.in/en/planning/regional-plan/final-rp-for-mmr) lists the sanctioned plan, land-use maps and survey-number material for this region. The [Matheran notification](https://mmrda.maharashtra.gov.in/sites/default/files/2021-09/Notification%20MoEF%20Matheran%20Eco-Sensitive%20Zone.pdf) describes the zone boundary. We have **not** digitized the official boundary or tested either spline for intersection. Proximity cannot be turned into an inside/outside finding.
- [GSI's landslide-hazard guidance](https://gsi.gov.in/landslide-hazard/) identifies geological maps, lineaments, geomorphology and field checks as inputs to slope-risk assessment. No site-specific geological cross-section or borehole record for these spline locations has been verified.

## Decision for the FRR

The original 1 km terrain model produced a conditional mixed numerical profile, but finer Copernicus samples invalidate it under the same 200 m maximum-cover assumption. Public railway records support the relevance of mixed construction in the broader area. They do not establish tunnelability, foundation conditions, environmental acceptability, land availability, or a realistic construction budget for this line.

Keep the Ghat recommendation at **investigate alternative alignments and mixed works**. Do not label the model's covered-ground nodes as final tunnels or assign tunnel kilometres. Before choosing a final arrangement, obtain an authoritative environmental boundary intersection, a finer bare-earth profile, groundwater and geotechnical data, portal sites, and a design of transitions to adjoining surface/elevated works. The current search lines can be compared as research cases, but neither is approved for construction.
