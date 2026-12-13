#!/usr/bin/env python3
"""Canadian business program status part of the sync. Imported by sync.py.

Source: https://phoenix-collective.app/data/canada-business-programs.json
Writes business-support/programs.{json,csv} and docs/business-programs.md.
Status is one of open, closed, rolling, unknown, as the official page read on the checked date. Unknown means the page did not show it.
"""
import csv, json, os, urllib.request

SOURCE = "https://phoenix-collective.app/data/canada-business-programs.json"
FIELDS = ["id", "name", "agency", "region", "region_name", "kind", "status", "eligibility", "support", "what_the_page_says", "official_url", "checked", "directory_organization_ids"]


def fetch():
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "canada-connectivity-data-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def sync(d, root):
    programs = d.get("programs") or []
    if len(programs) < 10:
        raise SystemExit("refusing to sync: program status export looks empty")
    out = os.path.join(root, "business-support")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "programs.json"), "w", encoding="utf-8") as f:
        json.dump(programs, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(out, "programs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(FIELDS)
        for p in programs:
            w.writerow(["; ".join(p.get(k) or []) if isinstance(p.get(k), list) else ("" if p.get(k) is None else p.get(k)) for k in FIELDS])
    meaning = d.get("status_meaning") or {}
    docs = os.path.join(root, "docs")
    os.makedirs(docs, exist_ok=True)
    with open(os.path.join(docs, "business-programs.md"), "w", encoding="utf-8") as f:
        f.write("# Canadian business program status\n\n%d funding and support programs for businesses, each with its status on the official page and the date it was checked. Checked %s.\n\n" % (len(programs), d.get("checked", "")))
        if isinstance(meaning, dict) and meaning:
            f.write("Status meanings:\n\n")
            for k, v in meaning.items():
                f.write("- **%s**: %s\n" % (k, v))
            f.write("\n")
        for n in d.get("notes") or []:
            f.write("%s\n\n" % n)
        f.write("Machine-readable: [business-support/programs.json](../business-support/programs.json), [programs.csv](../business-support/programs.csv). Live pages: https://phoenix-collective.app/canada/business-support/programs\n\n")
        f.write("| Program | Agency | Region | Status | Eligibility | Official page | Checked |\n|---|---|---|---|---|---|---|\n")
        for p in sorted(programs, key=lambda x: x["name"].lower()):
            f.write("| %s | %s | %s | %s | %s | [official page](%s) | %s |\n" % (p["name"], p["agency"], p.get("region_name", p["region"]), p["status"], p["eligibility"].replace("|", "/"), p["official_url"], p["checked"]))
    counts = {}
    for p in programs:
        counts[p["status"]] = counts.get(p["status"], 0) + 1
    return {"programs": len(programs), "by_status": counts, "checked": d.get("checked")}
