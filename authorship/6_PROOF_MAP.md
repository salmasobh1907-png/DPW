# 6. What would prove each part — without Claude or Salma

For each claim in this pack, the independent thing that would prove it, and whether we have
it yet.

| Claim | What proves it independently | Have it now? |
|---|---|---|
| The rules and design are Salma's | The session transcript (dated messages) + the git commit dates on GitHub | **Partly.** Transcript exists on claude.ai; commits are on GitHub. Not yet exported to a file Salma holds. |
| Salma handed this to IT on 1 Dec 2026 | The sent e-mail (mail-server date) + GitHub commit date | **Not yet** — the e-mail has not been sent. |
| The files were not changed after handover | The per-file SHA-256 manifest, re-checked by IT | **Yes** — `MANIFEST.sha256` + IT running `sha256sum -c`. |
| No real data / no credentials | The clean-work scan, re-run by anyone | **Yes** — `4_CLEAN_WORK.md`, repeatable. |
| Library licences | Each library's own LICENSE file, hosted inside DP World | **Not yet** — libraries are CDN-loaded, not vendored. |
| Who owns the work | The employment contract IP clause + company policy + a lawyer | **No** — contract not pasted; `1_OWNERSHIP.md` is NOT VERIFIED. |
| Egyptian law on naming / employee works | The official text of Law 82/2002 with article numbers | **No** — not read in this session; article numbers NOT VERIFIED. |
| The company agreed to how it was built (AI tool, personal GitHub) | A written reply from the manager (Asmaa) confirming it | **No** — not requested yet. |
| Salma is the business owner of the rules | Her name written as Business/Product Owner in IT's project plan | **No** — to be requested. |

## The short list to close the gaps
1. Paste the contract IP clause + IT policy → finishes section 1.
2. Read Law 82/2002 official text → fills the article numbers.
3. Send the handover e-mail (cc Asmaa, Ossama) → independent date.
4. Get Asmaa's written "Confirmed" on how it was built.
5. Ask IT to write your name as Business/Product Owner.
6. Run the git tag command in section 3.
