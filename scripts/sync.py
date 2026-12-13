#!/usr/bin/env python3
"""Sync the dataset from the Phoenix Collective site and rebuild CSVs and generated docs.

Usage: python3 scripts/sync.py [connectivity.json [business-support.json [programs.json]]]
Standard library only. Source: https://phoenix-collective.app/data/canada-connectivity.json
"""
import csv, json, os, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sync_business_support
import sync_programs

SOURCE = "https://phoenix-collective.app/data/canada-connectivity.json"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")


def load():
    if len(sys.argv) > 1:
        return json.load(open(sys.argv[1], encoding="utf-8"))
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "canada-connectivity-data-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def write_json(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=False)
        f.write("\n")


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def j(v, sep="; "):
    return sep.join(v) if v else ""


def main():
    d = load()
    for k in ("towns", "connectivity", "satellite_rebates", "roam_routes"):
        if not d.get(k):
            sys.exit("refusing to sync: empty section " + k)
    os.makedirs(DATA, exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)
    meta = {k: d[k] for k in ("name", "publisher", "license", "checked", "notes", "sources")}
    meta["counts"] = {k: len(d[k]) for k in ("towns", "connectivity", "satellite_rebates", "roam_routes")}
    write_json("metadata.json", meta)
    write_json("towns.json", d["towns"])
    write_json("town-connectivity.json", d["connectivity"])
    write_json("satellite-rebates.json", d["satellite_rebates"])
    write_json("roam-routes.json", d["roam_routes"])

    checked_towns = d["checked"]["towns"]
    write_csv("towns.csv",
              ["key", "slug", "name", "province", "county", "population", "lat", "lon", "wikidata", "wikipedia", "nearby_keys", "nearby_km", "page", "markdown", "checked"],
              [[t["key"], t["slug"], t["name"], t["province"], t["county"] or "", t["population"] if t["population"] is not None else "",
                t["lat"] if t["lat"] is not None else "", t["lon"] if t["lon"] is not None else "", t["wikidata"] or "", t["wikipedia"] or "",
                j([n["key"] for n in t["nearby"]], "|"), j([str(n["km"]) for n in t["nearby"]], "|"), t["page"], t["markdown"], checked_towns] for t in d["towns"]])

    rows = []
    for c in d["connectivity"]:
        p = c.get("providers") or {}
        lg = c.get("nearest_larger_town") or {}
        cl = c.get("climate_normals") or {}
        rows.append([
            c["key"], c.get("ised_gradient_50_10") or "", c.get("ised_gradient_km") if c.get("ised_gradient_km") is not None else "", c.get("ised_cells") or "",
            j(p.get("wired")), j(p.get("fixedWireless")), j(p.get("mobile")), j(p.get("satellite")),
            j(c.get("funded_projects")), j([x["name"] + " (" + x["address"] + ", " + str(x["km"]) + " km)" for x in c.get("libraries") or []]),
            lg.get("name", ""), lg.get("km", ""), lg.get("pop", ""),
            cl.get("station", ""), cl.get("km", ""), cl.get("period", ""), cl.get("snow", ""), cl.get("heavySnowDays", ""), cl.get("blowingSnowDays", ""), cl.get("freezingRainDays", ""), cl.get("janMeanC", ""),
            c["sources"]["providers_and_50_10"], c["sources"]["libraries"], c["sources"]["climate"], c["checked"],
        ])
    write_csv("town-connectivity.csv",
              ["key", "ised_share_households_50_10", "ised_cell_distance_km", "ised_cells", "wired_providers", "fixed_wireless_providers", "mobile_providers", "satellite_providers",
               "funded_projects", "libraries", "nearest_larger_town", "nearest_larger_town_km", "nearest_larger_town_population",
               "climate_station", "climate_station_km", "climate_period", "snow_cm_per_year", "heavy_snow_days", "blowing_snow_days", "freezing_rain_days", "january_mean_c",
               "source_ised", "source_libraries", "source_climate", "checked"], rows)

    write_csv("satellite-rebates.csv",
              ["province", "code", "status", "label", "from", "until", "amount", "window_note", "source_url", "page", "checked"],
              [[r["province"], r["code"], r["status"], r["label"], r["from"] or "", r["until"] or "", r["amount"] or "", r["window_note"] or "", r["source_url"] or "", r["page"] or "", r["checked"]] for r in d["satellite_rebates"]])
    write_csv("roam-routes.csv", ["slug", "name", "province", "wikipedia", "page", "markdown", "checked"],
              [[r["slug"], r["name"], r["province"], r["wikipedia"], r["page"], r["markdown"], r["checked"]] for r in d["roam_routes"]])

    # Generated docs
    with open(os.path.join(DOCS, "satellite-rebates.md"), "w", encoding="utf-8") as f:
        f.write("# Provincial satellite internet rebates in Canada\n\nWhat each official page said on its checked date. Confirm on the official page before you buy. A rebate is a reimbursement: eligible costs are paid up front.\n\n")
        f.write("| Province | Status | Detail | Source | Checked |\n|---|---|---|---|---|\n")
        for r in d["satellite_rebates"]:
            detail = (r["amount"] or r["window_note"] or "No provincial satellite rebate page found in this check.").replace("|", "/")
            src = "[official page](" + r["source_url"] + ")" if r["source_url"] else "none found"
            f.write("| %s (%s) | %s | %s | %s | %s |\n" % (r["province"], r["code"], r["label"], detail, src, r["checked"]))
    by = {}
    for t in d["towns"]:
        by.setdefault(t["province"], []).append(t)
    with open(os.path.join(DOCS, "towns-index.md"), "w", encoding="utf-8") as f:
        f.write("# Towns in the dataset\n\n%d towns. Machine-readable: [data/towns.json](../data/towns.json), [data/town-connectivity.json](../data/town-connectivity.json).\n" % len(d["towns"]))
        for prov in sorted(by):
            f.write("\n## %s (%d)\n\n" % (prov, len(by[prov])))
            for t in sorted(by[prov], key=lambda x: x["name"]):
                f.write("- [%s](%s)\n" % (t["name"], t["markdown"]))
    with open(os.path.join(DOCS, "roam-routes.md"), "w", encoding="utf-8") as f:
        f.write("# Canadian road and trail routes in the dataset\n\nRoute names with their Wikipedia article and the Phoenix Collective guide page.\n\n")
        for r in d["roam_routes"]:
            f.write("- **%s** (%s): [Wikipedia](%s), [guide](%s)\n" % (r["name"], r["province"], r["wikipedia"], r["markdown"]))
    bs_data = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else sync_business_support.fetch()
    bs = sync_business_support.sync(bs_data, ROOT)
    pr_data = json.load(open(sys.argv[3], encoding="utf-8")) if len(sys.argv) > 3 else sync_programs.fetch()
    pr = sync_programs.sync(pr_data, ROOT)
    meta["business_programs"] = {"source": sync_programs.SOURCE, "license": pr_data.get("license"), **pr}
    meta["business_support"] = {"source": sync_business_support.SOURCE, "license": bs_data.get("license"), **bs}
    write_json("metadata.json", meta)
    print("synced", meta["counts"], "checked", d["checked"], "business support", bs, "programs", pr)


main()
