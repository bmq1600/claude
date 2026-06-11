# McCue Paternal Line → Ireland — Research Package

**Researcher:** Claude Code (automated) · **Date:** 2026-06-11
**Objective:** Push the documented McCue paternal line (and the McConnell line that
married into it) back to the Irish-born immigrant ancestor(s) and, ideally, their
**county and townland** of origin — **without inventing a single node.**

---

## ⚠️ READ FIRST — Environment limitation (why the frontier is not broken here)

This task requires reading primary records held on **FamilySearch, Ancestry, the PA
State Archives image set, and the free Irish national portals.** In the execution
environment I was given, **none of those sources is reachable:**

| Capability | Status in this environment |
|---|---|
| `WebSearch` (Google-style snippets, US-only) | ✅ Works — but returns titles/URLs + a short snippet only |
| `WebFetch` (retrieve a page) | ❌ Returns **HTTP 403 for every domain tested**, including Wikipedia, tehistory.org, pa-roots.com, FindAGrave, the Irish census portal, and FamilySearch |
| Direct outbound network (`curl` in shell) | ❌ Blocked at the proxy — even `https://example.com` returns 403 |
| **FamilySearch API** (OAuth) | ❌ Token was **never supplied**, *and* the API host is unreachable from here even if it had been |
| FindAGrave / Ancestry / Irish census / NLI registers | ❌ All 403 |

**Consequence:** I could not open the two pivotal records the brief names —
the **1860 U.S. Census household** and **William L. McCue's 1919 PA death
certificate** — nor any Irish record. Per the brief's **HARD RULES §4**
("When blocked, don't guess — report the gap" and "Never fabricate"), I have
**not** promoted any immigrant ancestor, and I have **not** assigned any Irish
county or townland.

> **The frontier remains exactly where the brief left it.** The McCue and
> McConnell immigrants are still **UNKNOWN**. This package therefore delivers
> (a) the verified spine in GEDCOM form, (b) an honest frontier report, (c) a
> complete research log of every query run, and (d) a precise, repository-by-record
> playbook so the frontier can be broken the moment a source channel exists.

### What would unblock this (pick one)
1. **Run this brief in an environment with outbound web + a FamilySearch OAuth
   token** (developer.familysearch.org). Then the loop in `frontier-report.md` §"Next
   records" executes directly.
2. **Paste the records to me.** If you pull the 1860 census image, the 1919 and 1926
   PA death certificates, and the ~1881 marriage record yourself, paste the field
   contents (or images) into chat — I will parse, cross-check, and integrate them into
   the GEDCOM with citations and confidence tags, then run the Irish pivot.

---

## Files in this package

| File | Contents |
|---|---|
| `ancestry.ged` | GEDCOM 5.5.1 of the **verified spine only**, with source notes + confidence tags. |
| `ancestry-chart.md` | Human-readable version of the same chart. |
| `frontier-report.md` | The current oldest verified ancestor on each line, and the **single specific next record** (with exact repository/URL) to extend each. |
| `research-log.md` | Every search run: source, query, variants, result. Nothing repeated. |
| `ydna-strategy.md` | Stretch goal: Y-DNA plan for the direct paternal spine (Big Y-700, R-M222, surname projects). |

## Confidence tags used throughout
- **VERIFIED** — supported by a primary record (per the brief, the spine items each carry a source; treated as ground truth and not re-derived).
- **INFERRED** — probabilistic; the reasoning is stated inline.
- **UNKNOWN** — not yet established by any record. The immigrant generation is UNKNOWN.
