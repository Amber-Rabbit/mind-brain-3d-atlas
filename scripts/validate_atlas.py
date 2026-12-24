#!/usr/bin/env python3
"""Strict validator for data/mind-brain-3d-atlas.json.

Checks: counts (6 systems, 12 regions, 4 tracts, 3 guided tours), required fields,
complete bilingual EN/ZH text, valid system/region references, tract endpoints,
3D coordinates inside the bilateral brain shell (rx=1.0, ry=0.82, rz=1.22),
spatial faithfulness of pos_3d vs mni_approx, evidence citations (>=2 per region,
DOI + doi.org URL), palette hex validity, zero purple/violet colours, and absence
of disallowed personal/clinical references.

Usage:
  python3 scripts/validate_atlas.py            # offline structural checks
  python3 scripts/validate_atlas.py --online   # also verify every DOI via Crossref
Exit code 0 = all checks passed.
"""
import colorsys
import json
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "data", "mind-brain-3d-atlas.json")

EXPECTED_REGIONS = {"dlpfc", "vmpfc", "amygdala", "hippocampus", "acc", "anterior_insula",
                    "pcc_precuneus", "ventral_striatum", "broca_ifg", "wernicke_pstg", "v1", "cerebellum"}
EXPECTED_TRACTS = {"uncinate_fasciculus", "cingulum_bundle", "arcuate_fasciculus", "corpus_callosum"}
SHELL = (1.0, 0.82, 1.22)
SCALE = (78.0, 72.0, 112.0)

errors = []
checks = []


def check(name, ok, detail=""):
    checks.append((name, ok, detail))
    if not ok:
        errors.append(f"{name}: {detail}")


def nonempty(v):
    return isinstance(v, str) and v.strip() != ""


def has_cjk(s):
    return bool(re.search(r"[\u4e00-\u9fff]", s or ""))


def bilingual(obj, base, where):
    en, zh = obj.get(base + "_en"), obj.get(base + "_zh")
    ok = nonempty(en) and nonempty(zh) and has_cjk(zh)
    check(f"bilingual {base} @ {where}", ok, f"en={en!r:.60} zh={zh!r:.60}")


def shell_r(p):
    return math.sqrt(sum((p[i] / SHELL[i]) ** 2 for i in range(3)))


def hex_to_hls(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    return hue * 360, light, sat


def main():
    online = "--online" in sys.argv
    with open(PATH, encoding="utf-8") as f:
        raw = f.read()
    d = json.loads(raw)

    for k in ["metadata", "systems", "regions", "tracts", "guided_tours"]:
        check(f"top-level key {k}", k in d)

    # ---- metadata
    md = d["metadata"]
    for base in ["title", "subtitle", "disclaimer"]:
        bilingual(md, base, "metadata")
    insp = md.get("inspiration", {})
    check("inspiration credits Planum Atlas + Joshua Duquette",
          insp.get("name") == "Planum Atlas" and insp.get("creator") == "Joshua Duquette"
          and insp.get("url") == "https://planumatlas.com/"
          and "Planum Atlas" in insp.get("credit_en", "") and "Joshua Duquette" in insp.get("credit_zh", ""),
          str(insp)[:120])
    bilingual(insp, "credit", "metadata.inspiration")
    check("license MIT", md.get("license") == "MIT")
    check("educational-only disclaimer", "education" in md.get("disclaimer_en", "").lower()
          and "clinical" in md.get("disclaimer_en", "").lower() and "诊断" in md.get("disclaimer_zh", ""))

    # ---- systems
    systems = d["systems"]
    check("6 systems", len(systems) == 6, f"got {len(systems)}")
    sys_ids = {s["id"] for s in systems}
    check("system ids unique", len(sys_ids) == len(systems))
    for s in systems:
        for base in ["name", "description", "color_name"]:
            bilingual(s, base, f"system {s['id']}")

    # ---- regions
    regions = d["regions"]
    rids = [r["id"] for r in regions]
    check("12 regions", len(regions) == 12, f"got {len(regions)}")
    check("region ids match canonical set", set(rids) == EXPECTED_REGIONS,
          f"missing={sorted(EXPECTED_REGIONS - set(rids))} extra={sorted(set(rids) - EXPECTED_REGIONS)}")
    check("region ids unique", len(set(rids)) == len(rids))
    dois = []
    for r in regions:
        w = f"region {r['id']}"
        for k in ["id", "name_en", "name_zh", "system_id", "hemisphere", "depth", "parcellations",
                  "mni_approx", "pos_3d", "summary_en", "summary_zh", "koi_concepts", "evidence"]:
            check(f"field {k} @ {w}", k in r)
        for base in ["name", "summary"]:
            bilingual(r, base, w)
        check(f"system_id valid @ {w}", r["system_id"] in sys_ids, r["system_id"])
        check(f"hemisphere valid @ {w}", r["hemisphere"] in {"bilateral", "left-dominant", "right-dominant"}, r["hemisphere"])
        check(f"depth valid @ {w}", r["depth"] in {"cortical", "subcortical"}, r["depth"])
        p = r["parcellations"]
        check(f"parcellations keys @ {w}", all(k in p for k in ["destrieux", "hcp_mmp", "subcortical"]))
        labels = p.get("destrieux", []) + p.get("hcp_mmp", []) + p.get("subcortical", [])
        check(f"parcellation labels present @ {w}", len(labels) > 0 and all(nonempty(x) for x in labels))
        mni, pos = r["mni_approx"], r["pos_3d"]
        check(f"mni_approx 3 numbers @ {w}", isinstance(mni, list) and len(mni) == 3 and all(isinstance(v, (int, float)) for v in mni))
        check(f"pos_3d 3 numbers @ {w}", isinstance(pos, list) and len(pos) == 3 and all(isinstance(v, (int, float)) for v in pos))
        sr = shell_r(pos)
        check(f"pos_3d inside brain shell @ {w}", sr <= 1.0, f"shell radius {sr:.3f}")
        exp = [mni[0] / SCALE[0], mni[2] / SCALE[1], mni[1] / SCALE[2]]
        check(f"pos_3d consistent with mni_approx @ {w}", all(abs(a - b) < 2e-3 for a, b in zip(pos, exp)),
              f"pos={pos} expected≈{[round(v, 4) for v in exp]}")
        # spatial faithfulness: left -> X<0 ; anterior -> Z>0 ; posterior -> Z<0
        check(f"left/right sign @ {w}", (mni[0] < 0) == (pos[0] < 0) or mni[0] == 0)
        check(f"anterior/posterior sign @ {w}", (mni[1] > 0) == (pos[2] > 0) or mni[1] == 0)
        check(f"superior/inferior sign @ {w}", (mni[2] > 0) == (pos[1] > 0) or mni[2] == 0)
        kc = r["koi_concepts"]
        check(f"2-4 koi_concepts @ {w}", isinstance(kc, list) and 2 <= len(kc) <= 4 and all(nonempty(c) for c in kc))
        ev = r["evidence"]
        check(f">=2 evidence items @ {w}", isinstance(ev, list) and len(ev) >= 2, f"got {len(ev)}")
        for e in ev:
            ew = f"{w} evidence '{e.get('title', '')[:40]}'"
            for k in ["title", "authors", "year", "journal", "doi", "evidence_type", "finding_en", "finding_zh", "url"]:
                check(f"field {k} @ {ew}", nonempty(str(e.get(k, ""))) if k != "year" else isinstance(e.get(k), int))
            check(f"finding_zh Chinese @ {ew}", has_cjk(e.get("finding_zh", "")))
            check(f"DOI format @ {ew}", bool(re.match(r"^10\.\d{4,9}/\S+$", e.get("doi", ""))), e.get("doi"))
            check(f"url matches DOI @ {ew}", e.get("url") == "https://doi.org/" + e.get("doi", ""), e.get("url"))
            check(f"year plausible @ {ew}", isinstance(e.get("year"), int) and 1900 <= e["year"] <= 2026)
            dois.append(e.get("doi"))
    check("all evidence DOIs unique", len(set(dois)) == len(dois), f"{len(dois)} dois, {len(set(dois))} unique")

    # ---- tracts
    tracts = d["tracts"]
    tids = [t["id"] for t in tracts]
    check("4 tracts", len(tracts) == 4, f"got {len(tracts)}")
    check("tract ids match expected set", set(tids) == EXPECTED_TRACTS)
    for t in tracts:
        w = f"tract {t['id']}"
        for base in ["name", "role"]:
            bilingual(t, base, w)
        check(f"from_region valid @ {w}", t["from_region"] in rids, t["from_region"])
        check(f"to_region valid @ {w}", t["to_region"] in rids, t["to_region"])
        cp = t["control_points"]
        check(f">=4 control points @ {w}", isinstance(cp, list) and len(cp) >= 4, f"got {len(cp)}")
        for i, p in enumerate(cp):
            ok = isinstance(p, list) and len(p) == 3 and all(isinstance(v, (int, float)) for v in p)
            check(f"control point {i} shape @ {w}", ok)
            if ok:
                check(f"control point {i} inside brain shell @ {w}", shell_r(p) <= 1.0, f"shell radius {shell_r(p):.3f}")

    # ---- guided tours
    tours = d["guided_tours"]
    check("3 guided tours", len(tours) == 3, f"got {len(tours)}")
    for t in tours:
        w = f"tour {t['id']}"
        for base in ["name", "description"]:
            bilingual(t, base, w)
        steps = t.get("steps", [])
        check(f">=3 steps @ {w}", len(steps) >= 3, f"got {len(steps)}")
        for i, s in enumerate(steps):
            check(f"step {i} region valid @ {w}", s.get("region_id") in rids, s.get("region_id"))
            if "via_tract" in s:
                check(f"step {i} via_tract valid @ {w}", s["via_tract"] in tids, s["via_tract"])
            bilingual(s, "caption", f"{w} step {i}")

    # ---- colours: valid hex, zero purple/violet
    hexes = re.findall(r"#[0-9A-Fa-f]{3,8}\b", raw)
    bad_fmt = [h for h in hexes if not re.match(r"^#[0-9A-Fa-f]{6}$", h)]
    check("all hex colours are 6-digit", not bad_fmt, str(bad_fmt))
    purple = []
    for h in set(hexes):
        if re.match(r"^#[0-9A-Fa-f]{6}$", h):
            hue, light, sat = hex_to_hls(h)
            if 255 <= hue <= 325 and sat > 0.08:
                purple.append(h)
    check("zero purple/violet hex colours", not purple, f"found {purple}; scanned {len(set(hexes))} colours")
    words = re.findall(r"purple|violet|magenta|lavender|lilac|\bplum\b|紫", raw, flags=re.I)
    check("no purple/violet colour names", not words, str(words))
    for s in systems:
        check(f"system colour hex @ {s['id']}", bool(re.match(r"^#[0-9A-Fa-f]{6}$", s.get("color", ""))))
    for t in tracts:
        check(f"tract colour hex @ {t['id']}", bool(re.match(r"^#[0-9A-Fa-f]{6}$", t.get("color", ""))))
    print("palette:", ", ".join(sorted(set(hexes))))

    # ---- disallowed mentions
    low = raw.lower()
    for term in ["camh", "seiment"]:
        check(f"no mention of '{term}'", term not in low)

    # ---- optional online DOI verification
    if online:
        for r in regions:
            for e in r["evidence"]:
                try:
                    req = urllib.request.Request("https://api.crossref.org/works/" + e["doi"],
                                                 headers={"User-Agent": "mind-brain-3d-atlas-validator (mailto:none)"})
                    m = json.load(urllib.request.urlopen(req, timeout=30))["message"]
                    ct = (m.get("title") or [""])[0]
                    norm = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", s).lower())
                    title_ok = norm(ct)[:40] == norm(e["title"])[:40] or (len(norm(ct)) >= 15 and norm(e["title"]).startswith(norm(ct)))
                    yrs = [(m.get(k) or {}).get("date-parts", [[None]])[0][0] for k in ("published-print", "published-online", "issued")]
                    year_ok = e["year"] in [y for y in yrs if y]
                    check(f"Crossref DOI {e['doi']}", title_ok and year_ok, f"crossref title='{ct}' years={yrs}")
                except Exception as ex:
                    check(f"Crossref DOI {e['doi']}", False, str(ex))

    passed = sum(1 for _, ok, _ in checks if ok)
    print(f"{passed}/{len(checks)} checks passed")
    if errors:
        print("FAILED:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"OK: {len(regions)} regions, {len(tracts)} tracts, {len(tours)} guided tours, {len(dois)} citations validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
