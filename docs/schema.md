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

## business-support/organizations
id, name, region (code), region_name, category, category_label, website, description, member_directory, membership_cost, resources, events, procurement, note (each a plain fact from the organization's own site, blank when the site check found nothing to report), needs and sectors (keyword tags taken from the organization's own published text, not a ruling on eligibility; needs are funding, mentoring, digital adoption, employment, indigenous business, rural), source_url (the organization's website), checked (date read), page and markdown (Phoenix Collective pages)

## business-support/regions
code, name, kind (province, territory, multi, national), organizations, page, markdown

## business-support/programs
id, name, agency, region (code), region_name, kind, status (open, closed, rolling, unknown), eligibility, support, what_the_page_says, official_url, checked, directory_organization_ids
