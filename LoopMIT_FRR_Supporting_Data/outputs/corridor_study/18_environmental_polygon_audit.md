# Environmental polygon audit: coverage matters

**Status:** preliminary data-completeness test, **not environmental clearance**. Conducted 1 December 2026.

## Sources checked

The [MMRDA regional-plan page](https://mmrda.maharashtra.gov.in/en/planning/regional-plan/final-rp-for-mmr) provides the sanctioned Matheran Eco-Sensitive Zone plan and an exact link to its 1:100,000 land-use map. The map is also available through [MoEFCC](https://moef.gov.in/uploads/2021/08/2.-Land-Use-Map-for-Matheran-ESZ_100000-scale_final.pdf). Its PDF could not be retrieved for georeferencing in this working environment; a browser download from MMRDA timed out. The [Raigad district map-sheet index](https://raigad.gov.in/en/maps-for-gis-mapping-of-matheran-eco-sensitive-zone/) supplies many individual map sheets, not a verified ready-to-intersect boundary polygon in the page inspected.

We also downloaded a 1.5 MB **secondary** GeoJSONL extract labelled `Bharatmaps_Parivesh_Eco_Sensitive_Zones.geojsonl.7z` from the [India Geodata catalogue](https://yashveeeeeeer.github.io/india-geodata/). It describes 249 national eco-sensitive zone features. A full property-name scan found **zero features named Matheran**. Bounding-box inspection around the Mumbai–Ghat study area found entries for Sanjay Gandhi National Park and Bhimashankar Wildlife Sanctuary but none for Matheran. The absence of Matheran in this extract demonstrates a **coverage gap**; it says nothing about the legal status of either route. A second national layer was identified but its download timed out.

The local script `work/audit_environmental_polygon_coverage.py` reproduces the feature count and nearby-name search, and records the extracted file hash in `environmental_polygon_coverage_audit.json`.

The [2021 Gazette amendment to the 2003 Matheran notification](https://moef.gov.in/uploads/2021/09/document62.pdf) changes plan-approval and monitoring-committee provisions. Its text does not replace the listed boundary. The legal spatial reference remains the notified/sanctioned map and its authoritative interpretation.

## Decision for the corridor model

The current environmental status of the original and shifted Ghat lines is **unresolved**. The approximate Matheran latitude/longitude rectangle remains useful only to identify an early approach for investigation. Do not use a missing feature in a national GIS layer, or a point outside that rectangle, as proof of zone avoidance. Do not optimize a new route against this incomplete layer.

For the FRR, show the complete shifted line as a *geometric sensitivity case* with an environmental review gate. The competition study can report that an apparently useful national layer omitted a known local zone; this is a reproducible example of why source-coverage audits belong before geospatial route optimization. The exact legal intersection is outside the claims supported by the data currently retrieved.

## Local evidence

- Original archive: `Bharatmaps_Parivesh_Eco_Sensitive_Zones.geojsonl.7z` (external source file)
- Extracted features: `work/data/Bharatmaps_Parivesh_Eco_Sensitive_Zones.geojsonl`
- Exploratory route coordinates: `outputs/corridor_study/terminal_area_curve_geometries.json` and `ghat_lateral_candidate_300m.json`
