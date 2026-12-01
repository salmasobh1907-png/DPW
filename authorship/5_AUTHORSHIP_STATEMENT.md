# Authorship and handover statement

**Project:** DP World Platform — pricing tool prototype (dummy data)
**Author / designer:** Salma Ismail (Sobh), Ocean Freight System & Documentation Executive, Freight Forwarding, DP World Egypt
**Date:** 1 December 2026

## What this is
A working prototype of a pricing tool for the Ocean Freight team: from a rate request, through the rates and the offer, to the booking, the handover to operations and the after-sailing documents. It is one self-contained web page with **invented (dummy) data only**.

## What Salma created
- The **concept** and the **process design**: the whole flow and the screens for it.
- The **101 business rules** the tool applies (how the lowest rate is chosen, how missing information is handled, how profit is set per lane, the suspended carriers, the two Sokhna terminals, the after-sailing document chain, and the rest).
- The **decisions** recorded in `2_DECISION_LOG.md`, each with its date and commit.

## How it was built
- The code was written with an **AI coding assistant** (Claude Code), directed by Salma, on a **personal GitHub repository**, outside DP World systems. The git history shows the AI as the commit author; the **design and the rules are Salma's**, as the decision log and the session transcript show.
- Built with open web technology (HTML, CSS, plain JavaScript) and five permissively licensed libraries loaded from a public CDN (see `4_CLEAN_WORK.md`).

## Data
- **Dummy data only.** No real rates, customers, carriers, e-mails, passwords or keys. The scan in `4_CLEAN_WORK.md` is repeatable and returns clean.

## Fingerprints
- Handover commit: `869a4ad6e936f0153d8d94f0a5278ee97de3ddd9`
- Handover ZIP (`DP_World_Platform_IT_handover_2026-12-01.zip`) SHA-256:
  `6fabfe6a905c9dd905221ecb057986d39cc06c803ad35f9d902cc9d73852218d`
- Per-file list: `authorship/MANIFEST.sha256` (check with `sha256sum -c`).

## Scope of this statement
This records **authorship and handover facts**. It does **not** decide who owns the economic rights — that is set by Salma's employment contract, company policy and Egyptian law (see `1_OWNERSHIP.md`, which is not yet verified). This is not legal advice.
