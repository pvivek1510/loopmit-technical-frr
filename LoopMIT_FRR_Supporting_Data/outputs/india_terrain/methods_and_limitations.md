# India-wide terrain atlas: methods and limits

Copernicus DEM GLO-90 cloud-optimized GeoTIFF tiles were read for the 2,798,631 India-mask cells. The India boundary comes from Natural Earth 10m Admin-0 via datasets/geo-countries. The source is a digital **surface** model and includes vegetation/buildings. The final overview grid is 0.01° (about 1.1 km north-south; east-west spacing varies with latitude). Raster values are average-resampled from source tiles. Tile count and failed tiles are in `tile_manifest.csv`; coverage is 100.000%.

Local relief = maximum minus minimum elevation among valid cells in a 5×5 grid-cell window (~5 km). Grade (%) is 100 times the magnitude of a central-difference elevation gradient with longitude spacing adjusted by latitude; cells adjacent to missing/boundary cells are masked. Study-defined relief classes are <50 m, 50–<150 m, 150–<300 m, and ≥300 m. These cutoffs are descriptive and **do not choose surface, viaduct, or tunnel**. Area shares use cosine(latitude) weighting.

The map is for national screening and representative-region selection. It does not contain ground geology, land ownership, protected-area restrictions, flood hazard, or surveyed elevations. Do not calculate a final tube alignment from this 1 km product. Corridor analysis should return to the 90 m source and validate with better local surveys. Border depiction follows the Natural Earth data and is not a statement about political claims.

Sources: https://registry.opendata.aws/copernicus-dem/ ; https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM ; https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/
