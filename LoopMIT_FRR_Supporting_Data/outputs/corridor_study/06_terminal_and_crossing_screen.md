# Terminal-area and Mumbai crossing screen

**Status:** area-anchor sensitivity, not selected station sites or a feasible horizontal alignment. Reproducible code: `work/find_terminal_features.py` and `work/screen_terminal_area_curves.py`. Results: `terminal_area_curve_screen.json`, sampled line geometries, and the [report figure](../../../LoopMIT_FRR_Overleaf_Expanded/terminal_area_curve_screen.jpg).

## Mapped area anchors

- **BKC:** OSM node 5221297179, `railway=station`, `network=Mumbai Metro`, 72.8546797°E, 19.0606629°N. This locates an existing metro interchange **in the BKC area**, not the platform or available land for a Hyperloop station. The government identifies BKC separately as the Mumbai high-speed-rail terminal area. [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1522102&lang=2&reg=48).
- **Yelahanka:** OSM node 338274462, `railway=station`, `ref=YNK`, 77.5918938°E, 13.1050067°N. This locates the existing junction, not a Hyperloop parcel. Indian Railways maps Yelahanka in Bengaluru's network. [South Western Railway map](https://rb.indianrailways.gov.in/uploads/directorate/civil_engg/SystemMaps/2026/SWR%20System%20Map%20Routine_2026.pdf).

Both coordinates were extracted from the downloaded [Geofabrik India OSM PBF](https://download.geofabrik.de/asia/india.html). The point tags are preserved in `terminal_osm_features.json`. OSM is volunteered mapping and should be checked on site before engineering design.

## Same two corridor families with common area anchors

| Family | Curve | Length | Minimum analytic radius | Coarse outside-land-mask interval |
|---|---|---:|---:|---:|
| Western | Exact intermediate waypoints | 887.0 km | 66.83 km | km 9.04–13.12, 4.08 km sampled |
| Western | Modest smoothing | 880.9 km | 105.23 km | km 9.79–12.71, 2.92 km sampled |
| Inland | Exact intermediate waypoints | 1,022.0 km | 46.12 km | km 10.04–13.07, 3.03 km sampled |
| Inland | Modest smoothing | 1,015.4 km | 56.73 km | km 8.85–14.74, 5.89 km sampled |

All four pass the 25.69 km radius *mathematical* screen for the stated 700 km/h, 0.15g unbanked scenario. All four still flag the Mumbai-to-mainland transition. The flagged length is a **sampled coarse-mask interval**, not a measured bridge or tunnel span. Smoothing shifts intermediate waypoint positions by up to 7.4 km west and 9.4 km inland; these alternatives are search shapes, not fixed tube lines.

Changing from Mumbai/Bengaluru city-centre proxies to these area anchors changes the exact-waypoint lengths from 892.2 to 887.0 km (western) and 1,024.9 to 1,022.0 km (inland). This shows that terminal choice changes the geometry, but a numerical length shift by itself does not justify choosing either station area. Passenger access, land and approach structure remain open.

## Geography gate

The [official Thane Creek Flamingo Sanctuary ESZ notification](https://egazette.gov.in/WriteReadData/2021/230504.pdf#page=57) supplies legal boundary descriptions and coordinate tables. We have **not** completed a point-in-polygon test against those boundaries. The Mumbai approach is kept as `special crossing / unresolved`; neither environmental avoidance nor infringement is claimed. Likewise, this study has not screened all settlements, rivers, floodplains, protected areas or ownership along either family. Those layers are required before a horizontal candidate can be selected.

## Decision

Keep the two exact-waypoint and two modestly smoothed curves only as reproducible *search spines*. Do **not** feed them into a definitive surface/viaduct/tunnel allocator. The next computational step should test a vertical-profile method as a **sensitivity model** on these spines, while clearly withholding construction recommendations until geography and subsurface constraints are resolved.
