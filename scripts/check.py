#!/usr/bin/env python3
"""Sanity checks: files exist, rows carry sources and dates, no secrets or banned text."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

def load(name):
    return json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))

towns = load("towns.json")
conn = load("town-connectivity.json")
reb = load("satellite-rebates.json")
roam = load("roam-routes.json")
if len(towns) < 500: errors.append("too few towns")
if len(conn) < 500: errors.append("too few connectivity rows")
if len(reb) != 13: errors.append("expected 13 rebate rows")
date = re.compile(r"^\d{4}-\d{2}-\d{2}$")
for c in conn:
    if not date.match(c.get("checked", "")): errors.append("bad date " + c["key"])
    if not str(c["sources"]["providers_and_50_10"]).startswith("https://"): errors.append("no source " + c["key"])
for r in reb:
    if not date.match(r.get("checked", "")): errors.append("bad rebate date " + r["code"])
    if r["status"] == "open" and not r["source_url"]: errors.append("open rebate without source " + r["code"])
keys = {t["key"] for t in towns}
for c in conn:
    if c["key"] not in keys: errors.append("orphan " + c["key"])

bs = json.load(open(os.path.join(ROOT, "business-support", "organizations.json"), encoding="utf-8"))
if len(bs) < 100: errors.append("too few business support organizations")
for o in bs:
    if not str(o.get("source_url", "")).startswith("http"): errors.append("no source " + o["id"])
    if not date.match(o.get("checked", "")): errors.append("bad date " + o["id"])
    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", json.dumps(o)): errors.append("email in " + o["id"])

pr = json.load(open(os.path.join(ROOT, "business-support", "programs.json"), encoding="utf-8"))
if len(pr) < 10: errors.append("too few programs")
for p in pr:
    if p.get("status") not in ("open", "closed", "rolling", "unknown"): errors.append("bad status " + p["id"])
    if not str(p.get("official_url", "")).startswith("https://"): errors.append("no official url " + p["id"])
    if not date.match(p.get("checked", "")): errors.append("bad date " + p["id"])

import os
_extra = os.environ.get("BANNED_EXTRA", "").strip()
banned = re.compile(r"(sk_live|sk_test|whsec_|eyJhbGciOi|SUPABASE|SERVICE_ROLE|BEGIN [A-Z ]*PRIVATE KEY|api[_-]?key\s*[:=]|password\s*[:=]|Authorization: Bearer)", re.I)
if _extra:
    banned = re.compile(banned.pattern + "|(" + _extra + ")", re.I)
for base, _, names in os.walk(ROOT):
    if ".git" in base.split(os.sep): continue
    for n in names:
        p = os.path.join(base, n)
        if n == "check.py" or n == "LICENSE": continue
        try: text = open(p, encoding="utf-8").read()
        except Exception: continue
        m = banned.search(text)
        if m: errors.append("banned text %r in %s" % (m.group(0), os.path.relpath(p, ROOT)))
if errors:
    print("\n".join(errors[:30])); sys.exit(1)
print("ok", len(towns), "towns", len(conn), "connectivity rows")
