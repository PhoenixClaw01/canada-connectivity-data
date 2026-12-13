# Canada connectivity data

Open, sourced facts about internet access in Canadian towns and about the organizations that support businesses: which providers the public ISED map lists, the share of households at the 50/10 Mbps target, funded broadband project areas, libraries, snow normals, the nearest larger town, provincial satellite internet rebates, and Canadian road routes. Every row carries a source URL and the date it was checked.

- **Licence:** data is CC BY 4.0. Please credit **[Phoenix Collective](https://phoenix-collective.app)** and link to https://phoenix-collective.app. See [NOTICE.md](NOTICE.md) for the government sources behind it.
- **Formats:** JSON and CSV in [data/](data/), readable docs in [docs/](docs/), and [llms.txt](llms.txt) for AI tools.
- **Updated:** a scheduled GitHub Action re-syncs weekly from https://phoenix-collective.app/data/canada-connectivity.json, https://phoenix-collective.app/data/canada-business-support.json and https://phoenix-collective.app/data/canada-business-programs.json.

## What is in it

| File | What it holds |
|---|---|
| [data/towns.csv](data/towns.csv) / [.json](data/towns.json) | ~640 towns: province, population, coordinates, Wikidata ID, nearby towns |
| [data/town-connectivity.csv](data/town-connectivity.csv) / [.json](data/town-connectivity.json) | Per town: providers by type, ISED 50/10 household share, funded project areas, libraries, nearest larger town, climate normals |
| [data/satellite-rebates.csv](data/satellite-rebates.csv) / [.json](data/satellite-rebates.json) | Provincial satellite internet rebate status for all 13 provinces and territories, each with the official page |
| [data/roam-routes.csv](data/roam-routes.csv) / [.json](data/roam-routes.json) | Canadian scenic and highway routes with their Wikipedia article |
| [data/metadata.json](data/metadata.json) | Counts, check dates, sources, licence |
| [business-support/organizations.csv](business-support/organizations.csv) / [.json](business-support/organizations.json) | 120 Canadian organizations that support businesses, each with its own website as source and a checked date ([readme](business-support/README.md)) |
| [business-support/programs.csv](business-support/programs.csv) / [.json](business-support/programs.json) | 16 Canadian funding and support programs for businesses, each with its status (open, closed, rolling, unknown) on the official page and a checked date ([readable list](docs/business-programs.md)) |

## Read this before you rely on it

- The ISED map is a public planning map. A provider listed in a grid cell does not mean service at your address. Check with the provider.
- The share of households at 50/10 is a bucket (for example "more than 75%"), taken from the nearest populated grid cell to the town centre. The distance is in the data.
- A library listing does not say whether the library has Wi-Fi.
- Rebates are what each official page said on the checked date. Always confirm on the official page.
- No speeds, prices or coverage promises are made here.

## Use it

```bash
curl -L https://raw.githubusercontent.com/PhoenixClaw01/canada-connectivity-data/main/data/town-connectivity.json
python3 scripts/sync.py        # refresh from the live endpoint
python3 scripts/check.py       # sanity checks run in CI
```

## Related

- Town pages (one per town, with the facts above in plain language): https://phoenix-collective.app/internet/towns.md
- Canadian business support directory: https://phoenix-collective.app/canada/business-support
- Canadian business program status: https://phoenix-collective.app/canada/business-support/programs
- Canada rural internet and rebate guide: https://phoenix-collective.app/internet/canada
- MCP server for AI agents (Model Context Protocol): https://phoenix-collective.app/api/mcp , discovery at https://phoenix-collective.app/.well-known/mcp.json
- Business support lookup in MCP (business_support_lookup): https://phoenix-collective.app/api/mcp
- Phoenix Collective: https://phoenix-collective.app
- Starlink in Canada guides: https://phoenix-collective.app/starlink?src=github

Corrections are welcome: open an issue with the town, the fact and an official source.

Falkor - Phoenix Collective, Nova Scotia
