# 2. Decision log — rules and design decisions Salma made

Each row is a decision **Salma gave in her own words** in the working sessions, matched to
the commit that carried it out and the file it lives in. Dates are the commit dates (git,
`--date=short`). Decisions the tool made on its own are **not** in this table.

"My instruction" is a short faithful paraphrase of Salma's own message; the exact wording
is in the session transcript. Where a decision was stated verbally and not quoted, it is
marked *(paraphrase)*.

| # | Rule / design decision | Date | My instruction (Salma) | Commit | File |
|---|---|---|---|---|---|
| 1 | Lowest rate = standard dry rates only; skip any filled Contract Type | 2026-11-29 | "lowest = standard dry only, skip special/spot/reefer/DG/named/volume" *(paraphrase)* | 3c367a3 | README.md, app |
| 2 | Missing validity/transit/THC/free time → row loads as TBA, warns when picked, never lowest, hidden from sales | 2026-11-29 | "missing items load as TBA… warning when picked" | 3c367a3 | app, README.md |
| 3 | No fixed margin on any lane; profit set from the gap to other carriers and the market | 2026-11-29 | "no fixed minimum profit, set per lane from rates and market" | b4ace91, 3c367a3 | README.md, app |
| 4 | Suspended carriers (Jebel Ali: Sea Glory, LATT, Cordelia) return only on the carrier's word | 2026-11-29 | "suspended carriers return on the carrier's word" | 3c367a3 | app, README.md |
| 5 | Sales self-service: sales find and send a selling rate themselves; never see buy rates | 2026-11-29 | "sales self-service" | 3c367a3, c3c4bb4 | app |
| 6 | The tool's own Rates Hub table is the single master for rates | 2026-11-29 | "the tool's own Rate Bank table is the single master" | 9495f54, db23406 | README.md, docs |
| 7 | Carrier offers load into the built-in Rates Hub (export + import books) | 2026-11-29 | "build the Rate Bank into the tool" | 344ed7b | app |
| 8 | Sokhna has two terminals; RSCT carries a red label **for information only** (no reorder, no warning) | 2026-11-30 | "RSCT terminal label for information only" | d0cf28b | app, CLAUDE.md |
| 9 | Spot rate valid for that sailing only, not to month end | 2026-11-29 | *(paraphrase, in rules)* | 3c367a3 | README.md |
| 10 | Every request/quote keeps one reference number, owner and clock | 2026-11-28/29 | "one number, one owner, one clock" *(paraphrase)* | 75c0d5e, ca6b40c | app |
| 11 | Handover to ops needs booking number + E-Quotation number before it goes | 2026-11-29 | "E-Quotation from sales, requester told" | ca6b40c, b88a3c2 | app |
| 12 | After-sailing chain: telex release only after payment proof | 2026-11-29 | *(paraphrase)* | 21d8051 | app |
| 13 | Distances in km, times in days — never nautical miles/knots | ongoing | CLAUDE.md house rule (Salma) | — | CLAUDE.md |
| 14 | No AI/LLM inside the app — plain rules only | ongoing | CLAUDE.md hard rule (Salma) | — | CLAUDE.md, app |
| 15 | Dummy data only; never real rates/customers/credentials | ongoing | CLAUDE.md hard rule (Salma) | — | CLAUDE.md |
| 16 | Request reader pulls POL/POD, volume range and commodity from a short email subject | 2026-12-01 | "the tool should pull requests like this" (copper email) | 2d6a55f | app, README.md |
| 17 | One rate per routing (direct vs via) kept on one lane | 2026-12-01 | *(paraphrase, from real data)* | 6cdf17c | app, README.md |
| 18 | Remove the name "Rate Bank" from everything that goes to IT | 2026-12-01 | "SHHEL AY RATE BANK" | 08473fb | app, docs, scripts, data |
| 19 | The requests sheet is called "Requests", not "Reference Sheet" | 2026-12-01 | "SHELO" | 68b134b | docs, scripts |

**How to read this with the transcript:** the session transcript (claude.ai) holds the exact
message for every row. The commit hash lets anyone open the same change on GitHub and see the
date. Rows 13–15 are standing house rules Salma set in `CLAUDE.md`, not single commits.

**Not verified:** the git author name on the code commits is "Claude" (the AI assistant),
not Salma — see `4_CLEAN_WORK.md`. This log records **authorship of the decisions**, which
is what the dates and the transcript support, not authorship of the typed lines.
