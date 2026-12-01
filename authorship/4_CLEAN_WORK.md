# 4. Clean-work proof

## A. No real data in the handover files
Scanned every handover file (app page, docs, README, TAB_MAP, scripts, data, proof)
on 2026-12-01.

| Check | Method | Result |
|---|---|---|
| Real e-mail addresses | regex for `name@domain` excluding fonts/CDN/anthropic | **None.** Every address uses `.example`, the fake `.dpw` TLD, or `example.com` |
| Passwords / API keys / tokens / bearer / secrets | regex for those words followed by a value | **None found** |
| Real customer or carrier names with real rates | all carriers are invented (Sahara Feeder, Red Sea Express, Pharos Line, Orion Lines, Nile Star, Gulf Bridge, Delta Marine, Aurora Lines, …) | **Dummy only** |
| Credentials sheet | the app skips any sheet named credential/password | rule kept |

Sample of the addresses present (all dummy): `sales@pharosline.example`,
`pricing@nilestar.example`, `omar.fathy@pricing.dpw`, `tarek.mansour@ops.dpw`,
`pricing.test@example.com`.

Anyone can repeat the scan:
```
grep -roiE '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}' app docs README.md data | grep -viE 'example|\.dpw|googleapis|cloudflare|anthropic'
```
A clean run prints nothing.

## B. Third-party libraries (versions and licences)
The app loads five libraries from cdnjs with fixed versions. They are **not bundled** in
the repo, so the licence below is each library's **published licence**, not a local file.
Marked accordingly.

| Library | Version | Licence (published) | Verified against a local LICENSE file? |
|---|---|---|---|
| pdf.js | 3.11.174 | Apache-2.0 | NOT VERIFIED (loaded from CDN, not vendored) |
| SheetJS (xlsx) | 0.18.5 | Apache-2.0 | NOT VERIFIED (loaded from CDN) |
| jsPDF | 2.5.1 | MIT | NOT VERIFIED (loaded from CDN) |
| jspdf-autotable | 3.8.2 | MIT | NOT VERIFIED (loaded from CDN) |
| Inter + IBM Plex (Google Fonts) | — | OFL-1.1 | NOT VERIFIED (loaded from Google Fonts) |

To make these **verified**: in production, host each library inside DP World and keep its
`LICENSE` file next to it; then this table can cite the file. All five licences above are
permissive and allow internal business use; confirm with IT when the libraries are hosted
inside.
