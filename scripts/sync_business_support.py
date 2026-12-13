#!/usr/bin/env python3
"""Business-support directory part of the sync. Imported by sync.py.

Source: https://phoenix-collective.app/data/canada-business-support.json
Writes business-support/organizations.{json,csv}, business-support/regions.csv and docs/business-support.md.
"""
import csv, json, os, urllib.request

SOURCE = "https://phoenix-collective.app/data/canada-business-support.json"


def fetch():
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "canada-connectivity-data-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


ORG_FIELDS = ["id", "name", "region", "region_name", "category", "category_label", "website", "description", "member_directory", "membership_cost",
              "resources", "events", "procurement", "note", "needs", "sectors", "source_url", "checked", "page", "markdown"]


def sync(d, root):
    orgs = d.get("organizations") or []
    regions = d.get("regions") or []
    if len(orgs) < 50 or not regions:
        raise SystemExit("refusing to sync: business-support export looks empty")
    out = os.path.join(root, "business-support")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "organizations.json"), "w", encoding="utf-8") as f:
        json.dump(orgs, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(out, "organizations.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(ORG_FIELDS)
        for o in orgs:
            row = []
            for k in ORG_FIELDS:
                v = o.get(k)
                row.append("; ".join(v) if isinstance(v, list) else ("" if v is None else v))
            w.writerow(row)
    with open(os.path.join(out, "regions.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "name", "kind", "organizations", "page", "markdown"])
        for r in regions:
            w.writerow([r["code"], r["name"], r["kind"], r["count"], r["page"], r["markdown"]])
    docs = os.path.join(root, "docs")
    os.makedirs(docs, exist_ok=True)
    with open(os.path.join(docs, "business-support.md"), "w", encoding="utf-8") as f:
        f.write("# Canadian business support directory\n\n%d organizations that support businesses, with the organization's own website and the date it was checked. %s\n\nMachine-readable: [business-support/organizations.json](../business-support/organizations.json), [organizations.csv](../business-support/organizations.csv). Live pages: https://phoenix-collective.app/canada/business-support\n" % (len(orgs), d.get("notes", [""])[0]))
        for r in regions:
            f.write("\n## %s (%d)\n\n" % (r["name"], r["count"]))
            for o in sorted([x for x in orgs if x["region"] == r["code"]], key=lambda x: x["name"]):
                f.write("- [%s](%s): %s ([page](%s), checked %s)\n" % (o["name"], o["website"], o["description"], o["markdown"], o["checked"]))
    return {"organizations": len(orgs), "regions": len(regions), "checked": d.get("checked")}
