"""
exposure_audit.py - find validation sources that raters or the rubric may have been
exposed to, and replace them by a fixed rule from the pre-set reserve list.

Run BEFORE any validation scoring and BEFORE OSF registration. Read-only: it never
edits the repo or the workbook. Output is a markdown report plus a CSV.

Usage (from the repo root, Windows CMD or Linux):
    python oi-review/exposure_v1/exposure_audit.py --repo . --inputs oi-review/exposure_v1/exposure_inputs.json --out oi-review/exposure_v1/output
Needs openpyxl to read the workbook (pip install openpyxl). Without it, pass
--validation-csv Validation.csv (downloaded tab) and --reserves "id1;id2;...".

Exposure rule (a source is EXPOSED if any one holds):
  E1  it has AI scores in oi-review/pilot_v1/pilot_scores_ai.csv (committed 1 Nov 2026, c7b725b)
  E2  it is one of the papers in the locked AI-P1.0 file (list in exposure_inputs.json)
  E3  it is cited in the anchor questions of oi-review/pilot_v1/pilot_findings.md
      ("Where the anchors are unclear"), i.e. it was used to develop the rubric
  E4  it is on the group reading list or was discussed at a sync (exposure_inputs.json)
  E5  it is the target of, or a cited comparator in, the team's own replication
      (an ID or first-author name found in pong-replication/README.md or DEVIATIONS.md)
  E6  a rater declared prior exposure on the attestation form (exposure_inputs.json)
Replacement rule: each exposed validation source is replaced by the next UNEXPOSED
reserve of the SAME TRACK (Empirical vs Review/grey), in the reserve order of
Protocol row 26. The track split of the final set must equal the original split.
"""
import argparse, csv, json, os, re, sys
from urllib.parse import unquote

ID_RX = re.compile(r"(10\.\d{4,9}/[^\s,;()|]+|\d{4}\.\d{4,5}|PMC\d+|pubmed\.ncbi\.nlm\.nih\.gov/(\d+)|pmid:(\d+))", re.I)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def ids_in(text):
    out = set()
    for m in ID_RX.finditer(unquote(text or "")):
        if m.group(2):
            out.add(m.group(2))
        elif m.group(3):
            out.add(m.group(3))
        else:
            out.add(m.group(1).lower().rstrip("/."))
    return out


def track_of(t):
    return "Empirical" if (t or "").strip().lower().startswith("empirical") else "Review/grey"


def load_sources(path):
    """Included sources table from review_sources.md."""
    rows, section = [], None
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section and section.startswith("Included") and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 6 and cells[0].isdigit():
                rows.append({"n": int(cells[0]), "title": cells[1], "type": cells[3],
                             "track": track_of(cells[3]), "link": cells[5], "ids": ids_in(cells[5])})
    return rows


def find_source(sources, title=None, idset=None, surname=None):
    if idset:
        for s in sources:
            if s["ids"] & idset:
                return s
        # also try ID appearing anywhere in the link (e.g. cell.com links)
        for s in sources:
            link = unquote(s["link"]).lower()
            # DOI may appear only as its suffix in publisher URLs (nature.com/articles/<suffix>)
            if any(i in link or (i.startswith("10.") and "/" in i and i.split("/", 1)[1] in link) for i in idset):
                return s
    if title:
        nt = norm(title)
        for s in sources:
            if norm(s["title"]) == nt:
                return s
        for s in sources:
            if nt and (nt in norm(s["title"]) or norm(s["title"]) in nt):
                return s
    if surname:
        for s in sources:
            if re.search(r"\b" + re.escape(surname.lower()) + r"\b", s["title"].lower()):
                return s
    return None


def load_workbook_bits(xlsx):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    val = []
    for row in wb["Validation"].iter_rows(min_row=6, values_only=True):
        if len(row) > 1 and row[0] and row[1] and (row[0], row[1]) not in val:
            val.append((row[0], row[1]))
    reserves = None
    for row in wb["Protocol"].iter_rows(values_only=True):
        if len(row) > 1 and row[0] and str(row[0]).lower().startswith("validation extension list"):
            reserves = str(row[1])
    return val, reserves


def parse_reserves(text):
    items = re.findall(r"(\d+)\.\s*([^;]+)", text or "")
    return [(int(n), v.strip().rstrip(".")) for n, v in items]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--inputs", required=True, help="exposure_inputs.json")
    ap.add_argument("--validation-csv")
    ap.add_argument("--reserves")
    ap.add_argument("--out", default="audit")
    a = ap.parse_args()
    R = lambda *p: os.path.join(a.repo, *p)
    inputs = json.load(open(a.inputs, encoding="utf-8"))
    sources = load_sources(R("oi-review", "search", "review_sources.md"))
    problems = []
    if len(sources) != 41:
        problems.append(f"review_sources.md lists {len(sources)} Includes, expected 41")

    # validation set and reserves
    if a.validation_csv:
        val = []
        for r in csv.reader(open(a.validation_csv, encoding="utf-8")):
            if len(r) > 1 and r[1] in ("Empirical", "Review") and (r[0], r[1]) not in val:
                val.append((r[0], r[1]))
        reserves_txt = a.reserves
    else:
        val, reserves_txt = load_workbook_bits(R("oi-review", "workbook", "OI_scoring_workbook_v1_2_2026-11-09.xlsx"))
    vset = []
    for i, (title, trk) in enumerate(val, 1):
        s = find_source(sources, title=title)
        if not s:
            problems.append(f"validation source {i} not matched in review_sources.md: {title}")
            continue
        if track_of(trk) != s["track"]:
            problems.append(f"track mismatch for {title}: workbook {trk}, sources {s['type']}")
        vset.append(dict(s, vpos=i))
    reserves = []
    for pos, ident in parse_reserves(reserves_txt):
        s = find_source(sources, idset=ids_in(ident) or {ident.lower()})
        if not s:
            s = next((x for x in sources if ident.lower().rstrip("/") in x["link"].lower()), None)
        if not s:
            problems.append(f"reserve {pos} not matched: {ident}")
            continue
        reserves.append(dict(s, rpos=pos))

    # exposure evidence
    reasons = {}  # source n -> list of reasons

    def flag(s, code, why):
        if s:
            reasons.setdefault(s["n"], []).append(f"{code}: {why}")

    aliases = {k.lower(): v for k, v in inputs.get("aliases", {}).items()}

    def match_input(name, code):
        """Match a hand-entered name (full title, 'X et al.' surname, or alias). Unmatched or
        ambiguous inputs are reported as problems instead of being silently skipped."""
        key = name.strip().lower()
        if key in aliases:
            name = aliases[key]
        nt = norm(name)
        exact_hits = [x for x in sources if norm(x["title"]) == nt]
        if len(exact_hits) == 1:
            return exact_hits[0]
        hits = [x for x in sources if re.search(r"\b" + re.escape(name.split()[0]) + r" et al", x["title"])] if len(name.split()) == 1 else []
        if not hits:
            hits = [x for x in sources if nt and (nt in norm(x["title"]) or norm(x["title"]) in nt)]
        if len(hits) == 1:
            return hits[0]
        if not hits:
            problems.append(f"{code} input not matched to any source: '{name}' (use the full title or add an alias)")
        else:
            problems.append(f"{code} input ambiguous: '{name}' matches " + "; ".join(f"#{x['n']} {x['title'][:50]}" for x in hits))
        return None

    pilot_csv = R("oi-review", "pilot_v1", "pilot_scores_ai.csv")
    seen = {}
    for r in csv.DictReader(open(pilot_csv, encoding="utf-8")):
        seen.setdefault(r["paper_id"], [r["paper"], 0])[1] += 1
    pilot_src = {}
    for pid, (paper, k) in seen.items():
        s = find_source(sources, idset=ids_in(pid), surname=paper.split()[0])
        if not s:
            problems.append(f"pilot paper not matched to a source: {paper}")
            continue
        pilot_src[s["n"]] = (s, paper)
        flag(s, "E1", f"{k} AI item scores in public pilot_scores_ai.csv, committed 1 Nov 2026 ({paper})")
    for name in inputs.get("locked_file_papers", []):
        flag(match_input(name, "E2"), "E2", f"in locked AI-P1.0 file ({name})")
    # E3: only the anchor-question section counts (not the summary table or the 'not read' list)
    findings = open(R("oi-review", "pilot_v1", "pilot_findings.md"), encoding="utf-8").read()
    m = re.search(r"## Where the anchors are unclear(.*?)(\n## |\Z)", findings, re.S)
    if not m:
        problems.append("pilot_findings.md: section 'Where the anchors are unclear' not found; E3 not applied")
    anchor_txt = m.group(1) if m else ""
    for n, (s, paper) in pilot_src.items():
        names = {paper.split()[0]} | {a for a, t in inputs.get("aliases", {}).items() if norm(t) == norm(s["title"])}
        hit = sorted(x for x in names if re.search(r"\b" + re.escape(x) + r"\b", anchor_txt))
        if hit:
            flag(s, "E3", f"cited in the anchor questions of pilot_findings.md as {', '.join(hit)}")
    for item in inputs.get("reading_list", []):
        name = item["name"] if isinstance(item, dict) else item
        note = item.get("note", "") if isinstance(item, dict) else ""
        flag(match_input(name, "E4"), "E4", f"reading list/discussed ({name}) {note}".strip())
    repl_txt = ""
    for f in (("pong-replication", "README.md"), ("pong-replication", "DEVIATIONS.md")):
        if os.path.exists(R(*f)):
            repl_txt += open(R(*f), encoding="utf-8").read()
    repl_ids = ids_in(repl_txt)
    for s in sources:
        first = re.match(r"([A-Z][a-z]+) et al", s["title"])
        hit_id = bool(s["ids"] & repl_ids)
        hit_name = bool(first and re.search(r"\b" + first.group(1) + r"\b", repl_txt))
        if hit_id or hit_name:
            flag(s, "E5", "target of or comparator in the team's Pong replication")
    for att in inputs.get("rater_attestations", []):
        for name in att.get("exposed_sources", []):
            flag(match_input(name, "E6"), "E6", f"{att['rater']} declared exposure ({name})")
    if len(vset) != 20:
        problems.append(f"validation set has {len(vset)} sources, expected 20")

    # replacement
    exposed_v = [s for s in vset if s["n"] in reasons]
    used = {s["n"] for s in vset}
    replacements, final = [], [s for s in vset if s["n"] not in reasons]
    for s in exposed_v:
        cand = next((r for r in reserves if r["track"] == s["track"] and r["n"] not in used and r["n"] not in reasons), None)
        if cand:
            used.add(cand["n"])
            replacements.append((s, cand))
            final.append(dict(cand, vpos=s["vpos"], replaced=s["title"]))  # takes the slot it replaces
        else:
            replacements.append((s, None))
            problems.append(f"no unexposed same-track reserve left for {s['title']}")
    skipped = [r for r in reserves if r["n"] in reasons]

    def split(xs):
        e = sum(1 for x in xs if x["track"] == "Empirical")
        return e, len(xs) - e
    o_split, f_split = split(vset), split(final)
    if o_split != (14, 6):
        problems.append(f"original validation split is {o_split}, expected (14, 6)")
    if o_split != f_split:
        problems.append(f"track split changed: original {o_split}, final {f_split}")

    # what the 12 Nov proposal would do
    prop = [r for r in reserves if r["rpos"] in (21, 22)]
    prop_final = [s for s in vset if not re.match(r"(Khajehnejad|Encoding tactile)", s["title"])] + prop
    p_split = split(prop_final)
    p_left = [s for s in prop_final if s["n"] in reasons]

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "exposure_audit.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["source_no", "title", "track", "in_validation_pos", "reserve_pos", "exposed", "reasons"])
        vpos = {s["n"]: s["vpos"] for s in vset}
        rpos = {s["n"]: s["rpos"] for s in reserves}
        for s in sources:
            w.writerow([s["n"], s["title"], s["track"], vpos.get(s["n"], ""), rpos.get(s["n"], ""),
                        "yes" if s["n"] in reasons else "no", " | ".join(reasons.get(s["n"], []))])
    L = []
    L.append("# Validation-set exposure audit\n")
    L.append("Generated by `exposure_audit.py`. Read-only check; nothing in the repo or workbook was changed. **Provisional until the inputs file is confirmed and both rater statements are in.**\n")
    L.append(f"Inputs: exposure_inputs.json (status: {inputs.get('status', 'unconfirmed')}).\n")
    L.append("## Exposed validation sources\n")
    L.append("| Val. # | Source | Track | Why |\n|---|---|---|---|")
    for s in exposed_v:
        L.append(f"| {s['vpos']} | {s['title']} | {s['track']} | {'; '.join(reasons[s['n']])} |")
    L.append(f"\n{len(exposed_v)} of {len(vset)} validation sources are exposed "
             f"({sum(1 for s in exposed_v if s['track']=='Empirical')} of {o_split[0]} empirical).\n")
    L.append("## Rule-based replacements (next unexposed same-track reserve, Protocol row 26 order)\n")
    L.append("| Out (val. #) | In (reserve #) | Track |\n|---|---|---|")
    for s, c in replacements:
        L.append(f"| {s['title']} ({s['vpos']}) | {c['title'] + ' (' + str(c['rpos']) + ')' if c else 'NONE LEFT'} | {s['track']} |")
    if skipped:
        L.append("\nReserves skipped because they are exposed themselves: " + "; ".join(f"{r['rpos']}. {r['title']}" for r in skipped))
    L.append(f"\nTrack split: original {o_split[0]} empirical / {o_split[1]} review-grey; after replacement {f_split[0]} / {f_split[1]}.\n")
    L.append("## The 12 Nov proposal (swap Khajehnejad and Liu for reserves 21 and 22)\n")
    L.append(f"- Track split after the proposal: {p_split[0]} empirical / {p_split[1]} review-grey (original {o_split[0]}/{o_split[1]}).")
    L.append("- Exposed sources it leaves in the set: " + ("; ".join(f"{s['title']}" for s in p_left) or "none"))
    L.append("\n## Final validation set (20)\n")
    L.append("| # | Source | Track | Note |\n|---|---|---|---|")
    for s in sorted(final, key=lambda x: x["vpos"]):
        note = f"replaces {s['replaced'][:40]}... (reserve {s['rpos']})" if s.get("replaced") else ""
        L.append(f"| {s['vpos']} | {s['title']} | {s['track']} | {note} |")
    cands = inputs.get("indirect_candidates", [])
    if cands:
        L.append("\n## Possible indirect exposure (team decision; NOT applied by the rule)\n")
        L.append("| Source | Why it might count |\n|---|---|")
        for c in cands:
            L.append(f"| {c['name']} | {c['why']} |")
    L.append("\n## Problems found by the script\n")
    L.extend([f"- {p}" for p in problems] or ["- none"])
    open(os.path.join(a.out, "exposure_audit.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
