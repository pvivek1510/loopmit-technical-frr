# Matheran Eco-Sensitive Zone: first spatial screen

**Status:** coarse bounding-box screen, **not** an official boundary intersection or clearance result. Reproducible values: `work/screen_matheran_bbox.py` and `matheran_bbox_screen.json`.

The [MoEF tourism master-plan report, section 1.9.2](https://moef.gov.in/uploads/2021/08/22.-Tourism-Master-Plan-Report-for-Matheran-ESZ-1.pdf) gives the Matheran Eco-Sensitive Zone's approximate geographic range as **18°54′–19°10′ N, 73°08′–73°19′ E**. We compared that rectangle with the two exploratory search splines at their native ~0.3 km point spacing. A rectangle includes land outside an irregular zone, so an overlap means only **possible environmental conflict requiring a legal-map check**.

| Search spine | Sampled chainage inside the broad geographic rectangle near the Ghat | Portion within our km 45–75 construction test |
|---|---:|---:|
| Western | about km 35.3–51.8 | about km 45.2–51.8 |
| Inland | about km 35.2–50.3 | about km 45.2–50.3 |

These are chainages of sampled points in the approximate rectangle, **not lengths inside the legal zone**. Both routes need the environmental gate before they can be treated as candidate alignments. The covered-ground flags in the later km 55–69 part of the Ghat test fall beyond the eastern edge of this published rectangle, but the official boundary and other protected/forest areas still need checking.

The [MoEF notification](https://moef.gov.in/uploads/2021/08/Notification-S.O.-133-E-on-Matheran-Eco-Sensitive-Area.pdf) defines the zone through named village, forest and buffer boundaries; it does not supply a usable coordinate polygon in the retrieved text. The [MoEF/MMRDA sanctioned 1:100,000 land-use map](https://moef.gov.in/uploads/2021/08/2.-Land-Use-Map-for-Matheran-ESZ_100000-scale_final.pdf) shows an irregular red boundary. The [Raigad district GIS-map page](https://raigad.gov.in/en/maps-for-gis-mapping-of-matheran-eco-sensitive-zone/) publishes map sheets rather than a verified vector boundary in the sources inspected. I did not convert any map image into a boundary or make an inside/outside legal claim.

**FRR treatment:** mark the km ~35–52 western and ~35–50 inland approach as an **environmental review corridor**. Keep both geometries as research spines. Do not call either an environmentally feasible route or tune the alignment around the rectangle as though it were the legal zone. A defensible intersection requires the authoritative georeferenced boundary or carefully controlled georeferencing of sanctioned maps, followed by an intersection report and review of applicable restrictions.
