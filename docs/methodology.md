# Methodology

**Providers and 50/10.** From ISED's National Broadband Internet Service Availability Map open data. Each town is matched to the map's hexagonal grid cells near its centre. Providers are counted by the number of nearby cells where they are listed ("3 of 4 cells"). The 50/10 field is ISED's bucket for the share of households with 50 Mbps down and 10 Mbps up, taken from the nearest populated cell; `ised_cell_distance_km` is how far that cell is from the town centre. The map does not list every satellite service.

**Funded projects.** Project layers on the same ISED map (for example Connect to Innovate, Universal Broadband Fund, provincial programs) that overlap the town's cells.

**Libraries.** Statistics Canada ODCAF v1.0 (2020). Facilities within 3 km of the town centre with "library" in the type; former, closed, archive and bookmobile entries are dropped. A listing does not say whether a library offers Wi-Fi.

**Climate.** Environment and Climate Change Canada normals for 1981-2010 from the nearest station within 40 km. The station and distance are in the row. These are old normals, not current weather.

**Nearest larger town.** In the same province, population at least 1.5 times the town and at least 5,000, within 120 km straight-line. The drive is longer.

**Population and coordinates.** Wikidata.

**Rebates.** Each provincial or territorial row records what the official page said on the checked date. "none_found" means no provincial satellite rebate page was found in that check; it is not a ruling that none exists.

**Nothing is invented.** If a fact could not be sourced for a town it is left blank.
