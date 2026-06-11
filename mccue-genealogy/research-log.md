# Research Log

Every access attempt this session, so nothing is repeated. Environment: only `WebSearch`
(snippet-level, US-only) returned data; `WebFetch` and direct `curl` were blocked (HTTP 403)
for **every** domain, so no page content or record image was ever retrieved.

## Connectivity probes (all blocking confirmed)
| # | Tool | Target | Result |
|---|------|--------|--------|
| C1 | WebFetch | familysearch.org/tree/person/details/279S-N7K | 403 (login-walled) |
| C2 | WebFetch | census.nationalarchives.ie/search | 403 |
| C3 | curl | magoo.com, findagrave.com, census.nationalarchives.ie, familysearch.org | 403 (all) |
| C4 | curl | example.com, google.com, en.wikipedia.org, irishgenealogy.ie, askaboutireland.ie | 403 (all) → proxy blocks all direct egress |
| C5 | WebFetch | chester.pa-roots.com; tehistory.org; irishgenealogy.ie | 403 (all) |
| C6 | WebFetch | en.wikipedia.org/wiki/Cedar_Hollow,_Pennsylvania | 403 |
| C7 | WebFetch | familysearch.org/ark:/61903/1:1:M8F6-1QM (a record ark) | 403 |
| C8 | WebFetch | findagrave.com memorial search; cemetery/44499 (Calvary) | 403 |

**Conclusion:** WebFetch is non-functional in this environment; the only egress is WebSearch.
No primary record could be opened. Frontier work deferred — see `frontier-report.md`.

## Searches run (WebSearch — snippet results only)
| # | Query | Variants/Domains | Result |
|---|-------|------------------|--------|
| S1 | William L. McCue 1856 PA Chester Co Willistown census Irish immigrant | — | Generic Chester Co census-index pages (chesco.org septennial returns 1793–1856; pa-roots; magoo.com 1900 census page). No match for the specific person in snippets. |
| S2 | Howard Davis McCue 1889 Cedar Hollow 1974 Strafford grave | domains: findagrave, familysearch, ancestry, billiongraves | No matching memorial in snippets. Note: "Strafford" also matches Strafford NH/MO cemeteries — disambiguate when fetching. A different "Howard McDowell McCue (1888–1963)" exists (not ours). |
| S3 | William McCue 1856 1919 Willistown wife Elizabeth McConnell | domains: findagrave, familysearch, ancestry | No match. Surfaced unrelated McConnell/McCown/McCue trees. |
| S4 | McCue family Cedar Hollow Tredyffrin Easttown 1860 1870 census Irish quarry | — | **Context leads only:** tehistory.org articles — "Cedar Hollow Quarries" (v42n4p117), "Old Houses and History of Devault and Cedar Hollow" (v38n2p043), "The Villages of Tredyffrin" (v44n1+2p027). Could not fetch (403). Useful for milieu, not for naming a person. |
| S5 | ancestors.familysearch.org 279S-N7K William McCue | — | The brief's tree IDs are in the **login-walled collaborative tree**, not the public `ancestors.familysearch.org` index; not surfaced. Unrelated public McCue profiles only. |
| S6 | "GMPF-D5D" OR "Howard Davis McCue" familysearch 1889 1974 | — | No match for GMPF-D5D in public index. |
| S7 | ancestors.familysearch.org McCue Willistown PA born Ireland 1856 | domain: ancestors.familysearch.org | Returned a list of unrelated public McCue profiles (Michael J McCue 1856–1947; George 1826–1903; Robert 1810–1895; James 1791–1846; etc.). **None tied by snippet to Willistown/Chester Co or to our 279S-N7K.** Not used — would violate §4 to link any of these without a record. |
| S8 | McCue Calvary Cemetery West Conshohocken FindAGrave Howard Davis | — | Confirmed **Calvary Cemetery, West Conshohocken** exists on FindAGrave (cemetery id 44499) — consistent with the brief's stated burial site. No individual McCue memorial extractable from snippets. |

## Candidate public profiles seen but NOT adopted (per HARD RULE §4)
These public `ancestors.familysearch.org` McCue profiles appeared in S7 search snippets.
**None is linked to our line** — adopting any without an attached primary record connecting it
to William L. McCue (279S-N7K) would be fabrication. Listed only so they are not re-searched:
`GC4Z-685` Michael J McCue 1856–1947 · `LDY7-3NN` George McCue 1826–1903 ·
`KDQ5-5DH` Robert McCue 1810–1895 · `LCSW-PSB` James McCue 1791–1846 ·
`MZCF-KFX` Sarah McCue 1840–1900 · `LTYS-FGP` Emily McCue 1863–1949.
**Action if pursuing:** open each only to check whether any household places it in Chester Co
PA c.1856–1880; do not link on name+date coincidence alone.

## Not yet attempted (blocked before reachable) — the real to-do list
- 1919 PA death cert (William L. McCue) — FamilySearch collection 1320976
- 1926 PA death cert (Elizabeth McCue née McConnell) — collection 1320976
- 1860 / 1870 / 1880 US Census, Chester Co — FamilySearch census collections
- ~1881 marriage record (Catholic parish / Chester Co)
- Calvary Cemetery memorials + linked kin (FindAGrave cemetery 44499)
- tehistory.org Cedar Hollow articles (v42n4p117, v38n2p043) — milieu context
- Irish sources — **deferred until a name+county exists** (see frontier-report.md)
