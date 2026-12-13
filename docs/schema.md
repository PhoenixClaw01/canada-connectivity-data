# Schema

All files share `key` = `<PROVINCE>:<slug>`, for example `NS:kentville`.

## towns
key, slug, name, province, county, population, lat, lon, wikidata, wikipedia, nearby (key + km), page, markdown, checked

## town-connectivity
key, ised_share_households_50_10 (bucket such as ">75% - 100%"), ised_cell_distance_km, ised_cells, wired_providers, fixed_wireless_providers, mobile_providers, satellite_providers (each "Name (N of M cells)"), funded_projects, libraries, nearest_larger_town (+ km, population), climate_station (+ km, period 1981-2010, snow_cm_per_year, heavy_snow_days, blowing_snow_days, freezing_rain_days, january_mean_c), source_ised, source_libraries, source_climate, checked

## satellite-rebates
province, code, status (open, ended, paused, none_found, unverified), label, from, until, amount, window_note, source_url, page, checked

## roam-routes
slug, name, province, wikipedia, page, markdown, checked

JSON files use the same fields (with providers and libraries as structured lists).
