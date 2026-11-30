# DP World Platform – pricing tool prototype (dummy data): IT handover pack

Business area: Ocean Freight Pricing, DP World Egypt · Contact: Salma Ismail (Pricing) · Date: 24 Nov 2026

Concept, process design and prototype: **Salma Ismail (Sobh)**, Ocean Freight System & Documentation Executive, 2026. The dated history of the work is in the repository commit log.

**This pack holds dummy data only.** Every carrier, customer, rate, trucking price, person and email in it is invented.
It holds no passwords, keys, tokens or personal data. It is safe to open, test and read. Share inside DP World only.

- Prototype online (dummy data): https://claude.ai/artifact/5k5VfRvCKzeCJdgmtSMyH6
- What IT needs to give, task by task (IT Needs Map): https://claude.ai/artifact/FTE1xbhb5gxes5oMrKAWtQ
- Plain-words overview of the prototype: https://claude.ai/artifact/AcHuKWDAGR9TgNSBSFpe36

Contents: 1 Pack contents · 2 What the tool does · 3 Architecture · 4 Screens and data mapping · 5 Data model ·
6 Business rules · 7 Integrations: prototype vs production · 8 Security and privacy · 9 What we ask from IT ·
10 Hosting options · 11 How to test · 12 Scripts · 13 Known limits

## 1. Pack contents

| Folder / file | What it is |
| --- | --- |
| `app/DP_World_Platform_DEMO.html` | The whole prototype: one HTML page (HTML + CSS + plain JavaScript). No server code. Open in Chrome or Edge. |
| `data/Demo Rate Bank Export (dummy data).xlsx` | Dummy Rate Bank in the team layout. Sheets: Rate Data Base, Reference Sheet, Bookings, Contacts. |
| `data/Demo Rate Bank Import (dummy data).xlsx` | Dummy import rates. Sheet: Import Rate Dashboard. |
| `data/demo_data.json` | The starting data of the page (the `const DATA = ...` line), as a readable file. |
| `scripts/` | Python 3 scripts (need `openpyxl`): Excel → data file → page, and back. |
| `TAB_MAP.csv` | One row per screen: data source → what it shows → what it feeds → where it is saved → production source. Opens in Excel. |
| `docs/DATA_SOURCES.csv` | Data Sources Register for the BTI meeting: one row per data source: who owns it, the cheapest way it reaches the tool, what we ask IT for, the cost, and the open question. Opens in Excel. |

## 2. What the tool does

One pricing desk for export and import requests:

1. A carrier offer or a customer request arrives by email.
2. Every email becomes a case with an owner and a response-time target (SLA).
3. Pricing opens the lane: route on a map, every carrier rate, lowest standard rate.
4. The tool adds profit (buy + profit = sell) and runs checks before sending.
5. The offer goes to the sales person; sales send the quote to the customer.
6. Sales record won or lost and feedback; managers see KPIs and reports.

Two views: **Pricing** (sees buy rates and profit) and **Sales** (sell rates only).

## 3. Architecture

```
 Prototype (today)                                   Production (proposal for IT)
 ─────────────────                                   ────────────────────────────
 Rates Hub table kept in the page (dummy rows)        Rates Hub table in the DP World database ─► API (list, add, update, delete); later NPM
 Test mailbox (dummy emails) ─► mail connector        M365 shared mailboxes (pricing@ …) ─► Microsoft Graph (read only, named boxes)
 Prototype host storage (small shared store)          DP World database with audit log (SharePoint Lists / Azure SQL)
 Prototype host "who is viewing"                      Entra ID single sign-on + security groups (Pricing, Sales, Leads, Network)
 One HTML page in the browser                         Same screens, hosted inside DP World; buy rates served only to Pricing
```

The page runs no AI model. All logic is plain JavaScript in the page. External libraries load from cdnjs with fixed
versions: pdf.js 3.11.174 (read PDF offers), SheetJS 0.18.5 (Excel), jsPDF 2.5.1 + autotable 3.8.2 (PDF). Fonts: Google Fonts.

## 4. Screens and data mapping (source → screen → effect)

Full table, one row per sub-screen: `TAB_MAP.csv`. Summary:

| Screen | Takes data from | Shows / does | Feeds |
| --- | --- | --- | --- |
| Inbox (Inbox, Team KPIs, Mailboxes & SLA) | Test mailbox (or sample emails inside the page) + sample cases + routing rules + mailbox list in the page | One list for every email: carrier offers and customer / sales / network requests. Each has one request number (Q-…), an owner and an SLA clock in working hours (Sun–Thu, Cairo). "Price it", "Read it into Carrier offers", reassign with log, work distribution (customer → owner), waiting-for-carriers list, KPIs by consignee / sales / network request. Sales see only their own requests and pricing's answers | Rates & offer, Offers & quotes, Carrier offers, Overview, manager KPIs |
| Rates & offer | Rate data + offers added from email + route map data | Three steps on one screen. 1 Lane and rates: map, all carrier rates on the lane, lowest standard 40', tick rates. 2 Profit and checks: buy + profit = sell for the container size of the request, terms, checks. 3 Offer email: email, PDF, send to sales. Sales see the same steps without buy and profit | Offers & quotes, decline log |
| Offers & feedback | Shared store: quotes, feedback | Offers, quotes, won / lost, hit ratio, sales feedback and replies | Overview, Carrier volumes |
| Rates Hub (Rate Data Base, Trucking rates, Load rates, Ask carriers) | Dummy Rate Bank + files dropped on the page (Excel, PDF, .msg, .eml) | Rate sheet, offer → rows, monthly rate request emails, log of pricing asks, row checks | Rates & offer |
| Trucking rates | Dummy trucking tables + rates added in the tool | Pickup in Egypt (EXW) and cross-border trucks | EXW part of the offer |
| Overview (Overview, Customer requests, Market alerts, Carrier volumes) | All screens above; Reference Sheet and Bookings | Today at a glance, requests by lane, alerts, volumes | Management view |
| Alliance loops | Reference list in the page | Liner services calling Egypt | Route choice |
| Help & settings | Text + shared store (config, edits) | Help; source file; fix a rate or request; suspend a carrier on a lane | Rates & offer, Customer requests |

## 5. Data model

### 5.1 Page data (`const DATA`, also `data/demo_data.json`)

| Key | Content | Built from |
| --- | --- | --- |
| `rates` | Export dry rates: `car, pol, pod, r20, r40, cur, valid, tt, ts, thc20, thc40, thccur, ft, cmt`, optional `type` (contract type) | Rate Data Base |
| `reefers` | Same, with `rf20, rf40` | Rate Data Base (reefer rows) |
| `imports` | Import rates: `car, pol, pod, r20, r40, cur, valid, ft, cmt` | Import Rate Dashboard |
| `requests` | Customer requests: `q` (number), `s` subject, `c` customer, `eg` Egypt port, `port` foreign port, `n20, n40, teu, st` (open / pending / won), `rec, quo` dates, `sales, pr, cmt` | Reference Sheet |
| `bookings` | `m` month, `car, vol, eq, teu, cg` consignee, `sh` shipper, `src, own` | Bookings |
| `contacts` | Carrier → [pricing email, sales email] (all `.example`) | Contacts |
| `lanes` | Summary per destination: rate count, valid count, lowest 40', cheapest carrier, carriers, months, requests, won, TEU, transit days | Calculated by `ratebank_to_data.py` |
| `egypt, ports, nodes, edges, attach, choke, alts, services` | Map: ports with lat/lon, sea network, chokepoints (Suez, Bab el-Mandeb …), alternative ports, liner services | Reference data (kept as is) |
| `health` | Row checks on the Rate Data Base | Calculated |
| `lcl` | LCL rates: `providers` (the NVOCCs that do LCL), `rows` = `car, pol, pod, wm` (rate per W/M), `min`, `cur, valid, tt, cmt` | Dummy: `make_dummy_lcl.py`. Production: LCL offers read like FCL offers |
| `hist` | Last month's standard rates: `month`, `rows` = `carrier\|POL\|POD` → `[rate20, rate40]` | Dummy: `make_dummy_history.py`. Production: a read-only copy of the Rates Hub rows kept at each month end |
| `asof` | Date of the data | Script |

### 5.2 Shared store collections (what users save)

| Collection | Saved when | Main fields |
| --- | --- | --- |
| `quotes` | Pricing sends an offer; sales send a quote; won / lost | `dir, pol, pod, customer, eq, qty, buy, sell, car, valid, status, reason, compPrice, booking, seller, pricedBy, toCust, followUp, no, reqId, created` |
| `extraRates` | A carrier offer is added from email or file | `car, pol, pod, r20, r40, rf20, rf40, cur, valid, tt, ts, thc20, thc40, thccur, ft, ct, cmt` |
| `feedback` | Sales report what the customer said | `dir, pol, pod, type, price, eq, customer, text, status, reply, created` |
| `declines` | A carrier says it cannot serve a lane | `car, pods, reason, date, subject, by` |
| `plog` | Pricing asks a carrier or colleague for something | `type, q, cust, lane, who, src, asked, answered, note` |
| `truckRates` | A trucking rate is added | `from, port, vendor, r20, r40, cur, valid, by, created` |
| `edits` | A rate or request is fixed in the tool, or a carrier suspended | `kind (rate / req / susp), act, key, orig, set, why, until, by, created` |
| `config` | Source file settings | `export_path, import_path, status` |
| `gwWatch`, `gwGri`, `gwMkt` | Market alerts: disruptions, rate-increase notices, market index values | `area, level, note, impact, src, date` / `car, lane, kind, amt, eff, src` / `date, idx, lane, val, unit, src` |

### 5.3 Browser-only storage (per user)

Inbox cases and their settings (`csState_v2`, `csSet_v1`; `csMy_v1` only if "My shift" is ever switched on), which mailbox emails were answered or read (`ibxDone`, `ibxRead`), "My status" and leave plans (`csAvail_v1`), the built-in Rates Hub and its log (`rbState_v1`), handovers and ops account owners (`hoState_v1`), carrier contacts and document requests (`cdState_v1`), theme, last screen, view (pricing / sales).
In production the cases must move to the database (see section 9).

## 6. Business rules built in

1. "Lowest 40'" uses standard dry rates only. Rows with a Contract Type (special, spot, reefer, DG, named customer, volume) are left out.
2. A rate with no validity date goes into the Rates Hub with the validity shown as TBA, highlighted. It is never the lowest rate. In Rates & offer pricing see it highlighted ("validity TBA · waiting for the carrier"); picking it for a quotation opens a message that the carrier has not confirmed the validity, and the remark "Validity to be confirmed by the carrier" goes on the quote. Sales do not see it. "Ask the carrier" on the row opens a draft asking for the validity, or to confirm the rate is for one request only (then the row carries a contract type such as Spot). When the carrier answers and the answer is read, the same row is completed and the mark goes. Anything else that is missing is handled the same way: a missing transit time, origin THC or free time shows TBA in the Rates Hub, the rate is highlighted in Rates & offer with what is missing, picking it opens the message, and the remark "To be confirmed by the carrier: …" goes on the quote. The filter "missing info (TBA)" lists these rows.
3. Profit on ocean freight only. THC, B/L, telex and local charges pass at cost.
4. Profit: no lane has a fixed number. It is suggested from the gap to the next carrier and the market level, so it is low where rates are low and higher where the gap is wide; pricing can edit it.
5. Offer vs quote: an offer goes to sales; it becomes a quote (and counts in hit ratio) only when sales mark it sent to the customer.
6. Checks before sending: stop on expired rate, suspended line, zero profit, offer valid after the carrier's validity. Warn when a rate ends within 3 days or a cheaper line exists.
7. Suspended carriers can be set per lane, with an end date, in Help & settings.
8. Sokhna: each Sokhna rate shows its terminal; DP World terminal rates show first; a warning appears when the picked rate loads at another terminal. In production the terminal should come from a Rates Hub column.
9. SLA per mailbox in working hours (Sun–Thu, Cairo). The clock stops at the first reply: "Send and submit" in the Inbox, "Send offer to sales" in Rates & offer, or "Read it into Carrier offers" for a carrier offer. Values are placeholders to agree with management.
12. One request number. Every email gets one number (Q-…) when it arrives, and the same number is used in the Inbox, the offer and the quotes log. Demo ranges: Q-1001… requests read from the mailbox, Q-2041… sample cases, Q-3001… carrier offers. In production one sequence gives the number when the mail connector saves the email.
13. My day. A card at the top of the Inbox, different for each viewer, built from plain rules on the tool's own data (no AI model). Pricing person: own requests over the SLA, next request due, requests with no owner, own open requests on a lane with no valid standard rate or whose lowest rate ends within 3 days, carriers that did not answer, new sales feedback, own status running longer than usual. Lead, in addition: team requests over the SLA, open requests owned by people who are not available, who is available now, leave in the next 7 days. Sales person: offers from pricing not yet sent to the customer, quotes ended with no result, follow-ups due, quotes ending soon, own requests still with pricing, answers to feedback, customers with no request for 60 days. The three most urgent lines show; the rest open under "more".
14. One search box in the top bar (shortcut: `/`). It finds requests by number, subject, sender or owner; offers and quotes by number, customer, lane, carrier or sales person; and lanes by port or carrier. Each viewer finds only what they may see: a sales person finds only their own requests and quotes, and lane results show the number of carriers, not the lowest buy rate.
15. No valid rate on a lane is never a dead end, and never a rate from memory. Rates & offer then shows: (1) the last known rates on that destination, marked "ended, reference only", with "Ask to renew"; (2) the nearest ports that do have valid rates, with the distance, to judge the level; (3) one rate request email to the carriers that serve the area, opened as a draft and added to "Waiting for carriers"; (4) "Log it as a request", which puts it in the Inbox with a number, an owner and an SLA clock. A sales user sees the nearest ports and "Ask pricing for this rate"; the open ask shows in their My day.
16. Rate history. In the Pricing view each standard buy rate shows how it moved since last month: ▲ and the amount (dearer, red), ▼ and the amount (cheaper, green), "= Oct" (no change) or "new". It is shown to pricing. The last-month numbers in this pack are invented by a script.
17. Lost quotes. A reason is required. For "Price too high" the competitor price is also required, or a tick that the customer did not say it. The sales person report then shows how far our sell was above the competitor price on average.
18. Parts of a request. One email can ask for several things (FCL, LCL, EXW pickup, trucking, air). The tool finds the parts from words in the email; a person can add a part. Each part is answered on its own, or marked "cannot offer" with a reason. The request stays open and its SLA clock keeps running until every part is closed. An answer that covers only some parts says "Still to come: …" in the email, the list shows "Parts 1/3", and My day reminds the owner. An offer sent from Rates & offer closes the FCL part (and EXW pickup when the offer is EXW). The LCL part is priced from the LCL card in Rates & offer (rule 21).
19. Handover to ops (Offers & feedback › Handover to ops). A quote marked Won shows as "no handover yet". Pricing starts the handover; it is filled from the quote. The email table has the team's layout: "Scope of Business" (OFR / Pickup/Delivery / Clearance / G-set, the chosen one in green) and "Shipment Details" with the rows Shipper Name, Cngee, Incoterms, UCR, Volume, POL, POD, Buying Rate, Selling Rate (number + "USD per" + container + what it includes), Freight Payment Term, Vessel ETD, Carrier Name, Billing Party, Pricing PIC, Control Party. BKG# is not a row: it goes in the subject, "Handover - <shipper> - BKG# <number>". "Copy table for the email" puts the table on the clipboard to paste in the draft. Ticks record the attached BC, SD and client thread. Rules: one handover per booking; a real booking number is required (no number = PEN, it is not sent); Buying = line net; Selling = the number the client accepted, never TBC, also for collect shipments; internal only, never to the client. It goes to the ops person who owns the account (table kept by the leads), and the email opens as a draft. Ops accept it or send it back with what is missing. A handed-over booking becomes a row in Bookings (Carrier volumes), and the request timeline gets a fifth step, "Handed to ops". Ops see buying and selling; sales cannot open the screen.
20. Automatic reply outside working hours. Every email that arrives outside working hours gets one automatic reply, on every mailbox and to every sender: customers, sales, DP World offices abroad and other departments. Only a carrier offer gets none. The reply gives the request number, the time it arrived in Egypt time with the time zone (UTC+2 or UTC+3), the working days (Sunday to Thursday; Friday and Saturday are the weekend), and when work starts on it. It is an acknowledgement, not the answer, so the SLA clock does not stop. The text and the on / off switch are in Inbox › Mailboxes & SLA. In this pack it is only shown inside the request: the page sends nothing. For real use the shared mailbox sends it (Exchange automatic reply, or a Power Automate flow that adds the request number), set up by IT, with the text approved by management.
21. LCL. LCL rates come like FCL rates, as offers from the lines, but only from the NVOCCs that do LCL. Rates & offer shows an LCL card on a lane those NVOCCs serve: buy per W/M (the larger of cbm and tons), minimum charge, transit and validity. Pricing types the volume, the weight and the profit per W/M; the card shows chargeable W/M, buy + profit = sell, and a ready line for the email. Worked example (dummy): 4 cbm and 1,200 kg = 4 W/M; 4 × USD 30 = buy USD 120; profit 4 × USD 10 = 40; sell USD 160. Below the minimum, the minimum applies to buy and to profit. Profit on LCL has no fixed rule. If a lane has no LCL rate, the request email goes only to the LCL NVOCCs. Sales see that LCL is possible, with no numbers.
22. Carrier documents (Offers & feedback › Carrier documents, for ops and pricing). After a handover is sent, the booking gets its documents: draft B/L, final B/L or telex release, freight invoice. For each one the screen names who to write to at the carrier and opens the email as a draft. The contact comes from a directory of each carrier's departments (documentation, booking, pricing, finance, import, operations) with three levels: team mailbox, supervisor, manager. The directory grows from carrier emails: plain rules read the sender address, the subject, the words and the job title in the signature, suggest the department and the level, and a person confirms. Waiting times are in working hours (draft B/L 24 h, final B/L 48 h, invoice 48 h after the request, then half of that after each step). When nothing comes in time the screen says the next step and the person: reminder to the desk, then the supervisor with the desk in copy, then the manager, then "phone and tell the customer". Each email lists what was sent before. In production the mail connector marks a document received when an email with the booking number and the document arrives; in this pack a person presses Received.
23. Re-quote. In the quotes log, pricing presses Re-quote on any export quote. Rates & offer opens on the same lane, customer and container, and step 2 shows a note: the last buy, profit and sell, the result, the competitor price if sales gave it, today's lowest standard buy and how it moved, and the room left under the competitor price. A quote that came from an email request is updated under the same request number when the new offer is sent.
24. Rate validity against the sailing date. The handover keeps the "valid until" date of the quoted rate. When the vessel ETD is after that date, the handover shows a warning and is not sent until pricing ticks that the carrier confirmed the rate for this sailing. The list of won quotes shows the validity date, in red when it has already passed.
25. Customer card. The search box also finds customers. The card shows requests in the Reference Sheet, how many were won, TEU asked, offers and quotes in the tool with the hit ratio, requests open now, the lanes they ask for, why we lost with the gap to the competitor price, the last offers and quotes (with Re-quote), and bookings handed to ops. Pricing sees buy and profit; a sales person sees only their own requests and quotes for that customer, with sell only.
26. Carrier scorecard (Overview › Carrier scorecard, pricing view). One row per line, from data already in the tool: on how many lanes it has the lowest 40' rate, valid rates, lanes, rates ending within 5 days, average 40' change against last month, declines, rate requests asked / answered / waiting with reminders, document requests with late ones and escalations, and TEU booked.
27. Free time calculator (Rates & offer, step 2, both views). Free days (taken from the first rate in the offer), the day the count starts, the day the container is back or out, the charge per day and the number of containers give the last free day, the days over and the cost. Worked example: 10 free days from 1 Dec → last free day 10 Dec; back on 14 Dec = 4 days over; 4 × USD 60 × 2 containers = USD 480. The first day counts; calendar days. The daily charge is typed by the person from the carrier's tariff.
28. Email templates. The Inbox reply box has six ready replies in English and Arabic: received and working on it, missing details, ask for the target rate, waiting for the carriers, follow-up on our offer, we cannot offer. The tool fills the sender's name, the request number and the time the answer is due. The person reads and edits before sending.
29. Weekly report (Overview › Weekly report). One page for management for the last 7 days, built only from the tool's data: requests received, answered, share inside the SLA, open and over the SLA now; offers made, won, lost, hit ratio and profit on won quotes; why we lost; lanes asked for with no valid rate; handovers and carrier documents; rates ending soon; one line per person. "Print or save as PDF" prints only the report.
30. Import. A handover has a direction, export or import. An import booking gets its own carrier documents: arrival notice, delivery order and freight invoice, asked from the line's import desk, with the same reminder and escalation steps. "New export handover" and "New import handover" start a handover for a booking that did not come from a quote in the tool. The pack has one sample import booking.
31. No duplicates. One place per job: (a) Carrier volumes is a part of the Carrier scorecard, not a tab of its own. (b) The Pricing log tab is gone: what it recorded by hand (who was asked, when, reminders, rates sent, bookings) is now recorded by the Inbox history, Waiting for carriers, the quotes log and the handover; its saved rows stay in the `plog` collection. (c) "Pricing: speed and offers" reads the same SLA clock as the Inbox, not the older 3 h / 9 h rule. Pricing has 6 menu items and 21 screens.
32. Glossary and self-service guide (Help). 36 words of the job in plain English and Arabic, with a filter; the search box in the top bar finds them too. A table lists the data a person can add with no IT access (carrier offers, trucking rates, carrier contacts, account owners, quote results, market notices, rate fixes).
33. Backup (Help). "Save a backup file" writes one JSON file with everything the page saved in this browser (cases, quotes, handovers, carrier contacts, status and leave plans, settings). "Load a backup file" checks that the file is from this tool, asks first, replaces the saved work and reloads. It is the only protection for the prototype's data, which lives in each browser; in production the database replaces it.
34. The bell. For pricing it also lists late carrier documents, handovers sent back by ops, won quotes with no handover and handovers waiting for ops, each with a button to the screen.
35. No flat profit by default. The tool suggests the profit from the gap to the next dearer carrier. When no dearer carrier exists on the lane (one carrier only, or the dearest one), there is nothing to compare with: the tool shows USD 100 only as a placeholder, marks it in red in the profit table, and "Send offer to sales" is refused until pricing types the profit for that option in the container size of the request. Open point for the owner: the other container size in the same email, and the sell rates a sales user sees when browsing such a lane, still use the placeholder.
36. Key accounts. Every customer has the automatic history on the customer card. A customer marked as a key account gets an "Account profile" on the same card: regular lanes with the agreed sell and its validity, tenders and contracts (period, lanes, TEU committed, status, next date), agreed free time and payment term, booked against committed volume, and the pricing and ops owners (read from the work distribution and the ops owner table, not stored twice). My day warns the lead and the pricing owner when an agreed rate has ended or ends within 7 days, and when a tender date is within 30 days. Sales read the profile and cannot change it. Saved in the browser as `kaState_v1`.
37. Change log (Help & settings › Change log, pricing view). One list, newest first, of who did what and when: request history, quotes logged and closed, handover steps, carrier document requests, reminders and escalations, and corrected Q meeting times. It reads the histories the screens already keep; nothing is typed. A person's status (break, lunch, leave) is not listed. Filter by kind or by a word; each row opens its screen. In production this is the audit log of the database.
38. Guided tour (Help). Ten numbered steps with a button each, from the Inbox to the weekly report, for a first look or to train a colleague. A sales user sees the five steps that apply to sales.
39. The Rates Hub is built into the tool (Rates Hub › Rate Data Base). Two books, Export and Import, each one table of rows with an id (R-1001…, I-1001…). A pricing user adds a rate, edits a row in place, or removes it. Checks: carrier, POL and POD are needed; the Egyptian port must be an Egyptian port; at least one rate; a second valid row for the same carrier, lane and contract type asks first. An edit needs a reason and a removal needs a reason; every change goes to the log with who, when, what and why, and to the Change log. Every other screen reads the same rows, so a change shows at once in Rates & offer, the lowest rate, the search and the scorecard. The page keeps the rows in the browser (`rbState_v1`); the sample rows from `const DATA` are only the first load. This page never reads or writes the team's Excel Rate Bank files. In production the two books are one database table behind an API with list, add, update and delete, and the log is its audit trail.
40. One master for rates: the tool's own Rates Hub table. Rates are added, edited and removed in the tool only. The Excel Rate Bank files stay view-only and untouched; the tool never reads or writes them.
41. Carrier offers go into the Rates Hub as normal rows (Rates Hub › Carrier offers › Add to Rates Hub; also "Load a carrier file or email" in the Rates Hub). The offer can be an email, pasted text, Excel, PDF, .msg or .eml. Same carrier + POL + POD + contract type = the same row: it is updated with what the offer says; a new lane is a new row; a row with no rate and no matching row is not loaded. An empty cell in an offer never wipes a filled cell, and a new price with no validity is loaded with validity TBA (rule 2). When rate, validity, transit time, free time or THC is missing, "Reply: ask for what is missing" opens a draft to the carrier; reading the carrier's answer completes the same row. Every load is in the change log as "From carrier offer: <email subject or file>". Works for the Export and the Import book.
42. Cut-offs on the handover (export). Three dates from the booking confirmation: empty pick-up, final SI + VGM, customs certificate + hold removal. Pricing or ops type them; each is ticked done. A cut-off after the vessel ETD blocks the handover. After the handover, a cut-off due today or tomorrow shows as due, and one that passed without the tick shows "the booking can be rolled to the next vessel"; both are in the bell. Every change is in the handover history.
43. One email to the shipper. "Draft: BC + cut-offs + ask for the SD" on the handover opens a draft with the booking number, carrier, route, volume, ETD, the cut-offs and the request for the shipping declaration (SD) with the UCR, not later than the SI cut-off. No rates in it. A person attaches the BC and sends.
44. E-Quotation number. The handover cannot be sent without the E-Quotation number, because ops create the shipment from it. Ops tick "Shipment created in the system"; an accepted booking with no shipment created is in the bell.
45. After sailing (Carrier documents, export). The order is: scanned B/L and the line's freight and THC invoices → payment proof to the line (our step, with the B/L number on it) → telex release / B/L surrender. "Payment proof sent" can be pressed only after the invoices are in. The telex release cannot be asked before the payment proof is recorded; its request email says the proof is attached.
52. Suspended carriers come back on the carrier's word. In Settings & sources › Suspend a carrier, "Service resumed" ends a suspension only after the carrier's update or announcement is written; it goes to the change log. When an offer from a suspended carrier is read, the tool says so, and says when the email itself announces that the service is back.
53. Sales self-service. Where the Rates Hub has a valid, correct rate for the lane, sales send the selling rate without asking pricing. Pricing is asked when there is no valid rate, the rate is special or spot, or the customer wants a lower price.
46. Next month's rates (Rates & offer). Lines publish a month's rates around the 28th. When some or all valid standard rates to the destination end this month, a line above the options says how many cover a sailing next month. When none does: "Copy the reply" gives the answer for the requester (rates not published yet, valid until the end of this month, we check again on the 28th), and pricing can set a reminder for the 28th. From that day, My day shows "Recheck <month> rates" for the lane until a rate for that month is in the Rates Hub. Reminders are kept in the browser (`rg-nm-v1`).
47. The line changes a booking (Carrier documents › Read a carrier email). Rules on the subject and text see three cases: booking amendment (vessel change, revised ETD or cut-off), rolled to the next vessel, cancellation. The booking is found by its number in the email. After a person confirms, the change is recorded on the booking and shows in Carrier documents, on the handover and in the bell until "Shipper told" is pressed. "Draft to the shipper" opens the right text for each case; a person fills what changed and sends. In production the same rules run on the ops mailbox.
54. Rates Hub. The tool's own rate table is called the Rates Hub (it was called Rate Bank). "Needs you" at the top counts, live: rows with missing info (TBA), rows that end within 7 days, expired rows, destinations with no rate for next month yet, and suspended carriers. Each number filters the table or opens the screen that fixes it. Renewing a month is one email per carrier, not one per lane: in Ask carriers each carrier's monthly request lists every lane of that carrier with no rate for next month yet.
55. Old price against new price. Before an offer is loaded, Carrier offers shows what it would change in the Rates Hub: new lanes, each price change with the old and new number, the difference and the percentage, and rows with the same price. A change of more than 20% is marked red and asks for a confirmation before loading, because it is often a reading or typing mistake.
56. Undo the last load. One button puts back every row the last load changed and removes the rows it added; the undo is in the change log.
57. Paste many rows (Rates Hub). A table copied from Excel with its header row is pasted in; columns are found by their header in any order (Carrier, POL, POD, 20 Rate, 40 Rate, Currency, Validity, Transit, Transhipment Port, 20 THC, 40 THC, Free Time, Contract Type, Comment). "Check the rows" shows how many are new, how many change a price (and which by more than 20%), how many are the same, and each row that will not load with its reason. Loading uses the same rules as a carrier offer and can be undone.
58. Request template (sales, commercial, network). In the sales Inbox, "New rate request" is a form with fixed fields: customer, POL, POD, quantity and equipment, commodity (all needed: if one is empty a message says the answer will be late and the request stays pending until it is completed, and the requester can still send it), then weight, incoterm, ready date, target rate, also needed (EXW pickup, trucking, LCL, air, destination charges) and notes. It becomes a request with one label per line (Customer:, POL:, POD:, Equipment:, Commodity:, Weight:, Incoterm:, Ready date:, Target rate:, Also needed:, Notes:), which the tool reads by label with no guessing. Internal requests are made inside the tool, not in Outlook. On the pricing side, a request with a needed line missing shows "Not complete". For a sales requester, "Send back to the requester" returns it inside the tool: the requester sees what is missing in their Inbox and "Complete it" opens the form filled with what was read. For a requester outside the tool (a network office), a draft lists what is missing and carries the request lines.
59. Dictionary (Rates Hub). Different words, one meaning: a table the tool keeps and the team adds to. Three kinds: column names ("40HQ", "Dest", "Expiry", "Free days"), port names ("Jedda", "Ain Sokhna") and carrier names. It starts with a list that ships with the page. When rates are read (Carrier offers, Paste many rows) each header, port and carrier is looked up first. A column or a port the tool does not know is asked once, on the spot ("Column … means", "Port … is the same as", or ignore / new port), saved, and understood every time after. The starting list has 500 words: column names, the UN/LOCODE code of 257 ports (from the public UN list, each checked against the port's position on the map, so "SAJED", "EGSOK" or "AEJEA" alone is understood), the official spellings ("Genova", "Antwerpen", "Ad Dammam"), and the ways the big carriers write a port ("Ain Sokhna", "Jeddah (Islamic Port)", "JNPT", "Dubai"). Plain look-up, no AI. Kept in the browser (`rg-dict-v1`).
60. Mailbox trail (Inbox, leads and the tool owner only). For each request of a shared mailbox the tool records who opened it, who took it, who returned it to the mailbox and why, and who answered it, each with the SLA time left at that moment. "Return it to the mailbox" needs a reason. The trail marks a person who opened the request and did not take it. Other users see only the normal case history. The record is about people's work, so real use needs the same staff notice and HR agreement as "My status".
61. Month. Every rate belongs to a month, the title the team files it under (NOV 2026, DEC 2026). The Rates Hub has a Month column and a month filter. Rates for next month that arrive this month are filed under next month: they are new rows, this month's rows stay as they are, and they are not used in quotes until the first day of their month ("not started"). The month of an offer comes from its "valid from" date, or from the "These rates are for" choice in Carrier offers, or from a Month column in a pasted table; with none of these it is this month, or next month when the offer arrives on or after the 20th and runs into next month. The same row = same carrier, POL, POD, contract type and month.
62. Contract type is a fixed list: Standard (empty), Spot, Special, Reefer, DG, Customer. Words in a loaded rate are put on the list ("spot", "reefer", "IMO", "named account"). The type a request needs is read from the request: reefer equipment or words like frozen and chilled mean Reefer; DG, IMO, hazardous or a UN number mean DG ("non-DG" does not); the request shows "Rate type needed", and a DG request says that standard rates do not apply.
63. How each carrier sends its rates (Rates Hub). A table per carrier: the format (rates written in the email, Excel sheet, PDF quotation, quote from the carrier's website), the name of its reference (for example "Quotation no."), how long the price holds (the month, a number of days, or hours / one sailing), and what is usually missing. When an offer from that carrier is read, the profile shows as a hint; a carrier whose price holds for hours loads as Spot; the carrier's quotation number is read from the text and kept on each row in the column "Carrier quote ref". The rows that ship with the page are samples for dummy carriers.
64. Fewer screens, no doubles. Customer requests is no longer a tab (the Inbox is the list of requests; the old view opens from the Overview as a detail). The Excel-look copy of the rates is folded under the Rates Hub. Loading rates is one page, "Load rates": one carrier's email, Excel or PDF, and under it a table of many carriers pasted from Excel. Suspending a carrier and "Service resumed" are in the Rates Hub, next to the count. The source-file card is gone from Settings. The 10-minute tour is the first task of the Task guide.
65. Waiting for the requester stops the clock. A request sent with mandatory fields missing stays pending. While it is pending the response clock is stopped and the pill reads "Waiting for the requester · clock stopped". When the requester completes it, the same request is updated (no second request), the clock starts again with the time that was left, and the step is logged on the case.
66. Sales see where their request stands. Each request a sales person sent shows one line: Received, Being priced (with the name of the pricing person), Waiting for the carrier, Offer sent; or Pending until they complete it.
67. One press from a request to the offer. When the Rates Hub holds a valid standard rate for the lane, the request shows it with the next carrier and the gap, and a button "Prepare the offer" that opens the lane with the rate ticked. With a target rate: if the buy is under the target, it shows the room left for profit (target minus buy); if the buy is over the target, it says the target cannot be met and by how much, and offers "Ask the carriers". The offer can still be prepared at the real rate. Worked example (dummy Rates Hub): buy USD 850, target 900 = room USD 50; target 700 = USD 150 over.
68. Ask the guide, and tickets (Help). A question in English, Arabic or Franco is matched by its words to the steps of the Task guide and to the glossary; the answers show the screen to open. It is plain word matching with a small Arabic and Franco word list, no AI. When nothing is found, or something looks wrong, the user opens a ticket (cannot find, looks wrong, need something new); the leads see all tickets and answer and close them; the user sees the answer in the same place. Kept in the browser as `rg-tickets-v1`. The Task guide has a task "Where things are" for the lists inside the Rates Hub (suspended carriers, dictionary, carrier profiles, undo).
69. G-set means genset (handover). The generator that keeps a reefer container cold on the truck. It is asked for only on a reefer shipment, only when the client needs it, and it is an extra fee. On a reefer handover the form asks "does the client need a genset?". The genset has no box of its own: its fee is added with the other charges. G-set on a dry container is an error. The word is in the glossary and in Ask the guide (English, Arabic, Franco).
70. More port spellings in the dictionary. 222 more ways people write 103 ports in emails: short names (ALX, PSW, KFK), local names, terminal names and typing mistakes (Sokhan, Jedah, Alexnadria, El Dek hila, Jabal Ali), plus 10 more port codes. Words only: no rates, no customer or contact names. A pasted row with one of these spellings is filed under the right port.
71. Equipment as people write it. A request with 1x40HC, 1*40'HQ, 2 X 20GP, 40RH or 40HR is read as DC, HC or RF (DV, GP, ST, SD = DC; HQ, HCD = HC; RH, HR, RE = RF). Open top, flat rack and tank are special equipment: the request says the standard rates do not apply and to ask the carriers. In a pasted or loaded rate table the headings 20DC, 40'HQ, 40HR, THCL 20, THC at POL 40, DEM/DET are found on their own.
72. Charge words in the glossary: OTHC / DTHC, BAF / EBS / LSS, ETS, PSS, WRS, CAF, ENS / AMS / ACI / AFR, SCS, OWS / HES, OOG, D/O, PTI, FAK, SOC / COC, each in English and Arabic. Ask the guide finds them (for example "othc", "40HQ", "wrs").
73. Thirteen more sea ports: Yanbu, Khalifa Port, Muscat, Gioia Tauro, Bremerhaven, Coega, Tuticorin, Zhangjiagang, Ensenada, Annaba, Nacala, Walvis Bay, Ennore, with their port codes and spellings. Coordinates: nine from the UN/LOCODE list; Annaba, Nacala, Walvis Bay and Ennore are not in that list with coordinates and were typed from general geography (to be checked). Each new port is tied to the sea-route point of its nearest existing port, so its distance is approximate (Coega, Nacala and Walvis Bay are far from that port). Tanger Med, Rades / Tunis and Toamasina were already in the tool as Tangier, Rades and Tamatave and are now other names for them. Suez, Safaga and the inland places (Cairo, Sadat City, 10th of Ramadan, Kampala) are not added.
74. An automatic reply or a bounce is not an offer. An email whose subject starts with "Automatic reply", "Out of office" or "Undeliverable" is labelled "not an offer" and has no button to read rates from it. Reply and forward marks in other languages (AW:, WG:, ODP:, RV:, SV:) are taken off the subject like RE: and FW:, so the email joins its thread.
75. More words. Glossary: 24 more terms in English and Arabic (fuel and security surcharges under their other names, destination charges, reefer plug-in, dead freight, vessel and voyage, SD, HBL / MBL / SWB, pre-alert, RFD, FAV, nomination, re-export, Egyptian origin only, bonded truck, lumpsum, rate card, COB / EOD). Dictionary: a few more port spellings (PSDW, PSDE, MUN, AQBA, Kohr Fakkan, Rhades, Nhavasheva) and the heading "Fee time" read as free time.
76. Suez and Safaga are loading ports. Both are in the list of Egyptian ports, with their codes and spellings (Port Tewfik, Safaja). They have no rates until rows are added in the Rates Hub.
77. Incoterms and commodities as people write them. C&F, CNF and C+F are read as CFR; Ex-works as EXW; F.O.B as FOB; DAT as DPU; also when the term is only in the text of the email. Heavy commodities (clinker, stone and gravel, iron ore, steel, ceramics and tiles), with their usual typing mistakes and Arabic names, show "heavy cargo: check the weight limit" on the request. Alfalfa asks for a Special rate, never the standard one.
78. Carrier announcements are recognised by the words of the subject: GRI, PSS, fuel surcharge, ETS, war risk or routing, service suspended, service update, spot vessel offer, rate circular, local charges change, customer advisory, schedule change. The email is labelled with its type and one line says what pricing does with it (for example: service suspended = add the carrier to Suspended carriers on that lane). Plain word rules, no AI. An ordinary reply with rates stays a carrier offer.
79. Ports written with words around them. "Via Piraeus Only", "Port Tangier", "Colombo (T/S)" are looked up without the extra words; "Direct" in the transhipment column means no transhipment port. A few more spellings (Piareus, Jaddah, Tianjin Xingang, Tanger, DAM, ALY).
80. A country is not a port. When a request or a pasted rate row names only a country (Italy, KSA, UAE, also in Arabic), the tool says so and lists that country's ports from the port codes (for example Italy: Ancona, Bari, Genoa, Livorno, Naples, Ravenna). The request counts as missing the port; the row is not loaded. 99 countries.
81. Dangerous goods class. "IMO class 3", "IMDG 4.1" or "UN 1263" in a request is read and shown with the class name (class 3 = flammable liquids) and the reminder to ask the carrier's approval with the MSDS.
82. Glossary: 21 more terms in English and Arabic, chosen from the term list of the public DCSA shipping glossary and written in our own words (arrival notice, notify party, carrier and merchant haulage, CY / CFS, roll over, port omission, gate-in / gate-out, NOR, in gauge, fumigation, HS code, service contract, VSA, feeder, eBL, free zone, IMDG classes, UN number / packing group / MSDS).
83. Currencies as people write them. In a pasted or loaded rate table US$, $, Euro, €, LE, dhs, SR and their names (also in Arabic) are read as the three-letter code (USD, EUR, EGP, AED, SAR; 30 currencies). An empty currency is USD.
84. Port coordinates checked. The coordinates of 233 ports of the tool were compared with an open list of sea ports (the marchah/sea-ports project on GitHub): all agree within 60 km, and the four differences found are mistakes in that list, not in the tool. Nacala, Walvis Bay and Annaba, typed earlier from general geography, are confirmed; Ennore and Safaga are not in that list and stay to be checked. Three more ports: Sharjah, Sines, Port Louis. Tartous is another name for Tartus.
85. Terminals in Egypt (Rates Hub). A table of the container terminals of the Egyptian ports, who runs each, and which lines are tied to it: Sokhna (DP World Sokhna; RSCT), Alexandria and Dekheila (AICT; ACCHC; Tahya Misr), Abu Qir (Hutchison), Damietta (DACT; DCHC), Port Said East (SCCT), Port Said West (PSCCHC). Each row is marked "Confirmed" (found in a public source on 30 Nov 2026) or "To confirm" (general knowledge, to be checked with the terminal). It is public information on terminals and operators; which line calls where changes with the service and must be confirmed with the terminal or the line. Under it the team places each carrier on its terminal, once (kept in the browser as `rg-term-v1`): the carrier's rates from that port then show the terminal, and in Sokhna a carrier placed on RSCT is flagged and listed after the DP World terminal rates.
86. Local charges by carrier, port and terminal (Rates Hub, inside Terminals in Egypt). A table of THC and other local charges with, for each row, the source and the day it was read. The page ships with three demo rows only. The team loads its own table by pasting it from Excel with its header row (Carrier, Direction, Port, Terminal, Equipment, Cargo, Currency, Amount 20', Amount 40', Effective from, Source, Read on, Note); port names and currencies go through the dictionary; kept in the browser as `rg-termchg-v1`; "Back to the demo rows" undoes it. A rate that has no THC of its own takes it from this table (same carrier and port, and the same terminal when the row names one; export, dry): the option shows "from the local charges table", the offer text carries it, and the rate is no longer TBA for THC. A rate with its own THC keeps it. A source file of the charges the carriers publish for Egypt is kept outside this folder, because it holds real figures.
87. Genset on a reefer request. In the sales request form, choosing a reefer container shows "Genset needed?" (yes or no); it is one of the mandatory answers for a reefer request. The answer travels with the request ("Genset: Yes") and pricing sees it; on a reefer request that does not say, pricing sees "not said: ask the requester".
48. Task guide (Help). Fifteen tasks of the job, step by step (rate request, booking, handover, shipment creation, new customer, new vendor, ops to sailing, B/L and telex, import, extras, no rate, booking changes, escalation, handing requests to a colleague, recurring tasks). Each step names the role that does it, never a person, and a button opens the screen that does it; a step with no screen is marked "outside the tool". A search box filters the steps. Sales see the same guide with buttons only to their own screens. The list is one table in the page (`GUIDE`).
49. Direct booking by ops (Handover to ops, ops view). For an account ops hold themselves on a contract rate, ops add the booking with no pricing handover: the same fields and checks (booking number, E-Quotation number, buying and selling, cut-offs), no attachments. Saved, it counts as accepted, shows "Direct by ops", and goes to the bookings and to Carrier documents like any other. Pricing see it read only.
50. E-Quotation number from sales. When sales mark a quote Won they type the E-Quotation number with the booking reference; the handover starts with it filled. The list of won quotes says when the number is still missing.
51. A booking changed by the line: the requester is told too. Two drafts, one to the shipper and one to the requester (the sales person or office that asked), and one tick "Both told".
10. Spot rates only when the carrier says spot; valid for that sailing only.
11. Sales work with the selling rate: it is what they send to the customer. Buying rates, profit and the market band are on the pricing and ops screens.

## 7. Integrations: prototype vs production

The prototype runs as one page on a prototyping platform that gives the page a few small services through
`window.claude.use(...)`. Each one has a DP World replacement:

| Call in the code | Prototype | Production |
| --- | --- | --- |
| `use("db")` | Small shared store (collections in 5.2) | DP World database with audit log, behind an API |
| `use("user")` | Name and id of the viewer | Entra ID single sign-on; roles from security groups |
| `use("mcp")` → mail tools `search_threads`, `get_thread`, `send_message` | Reads a **test mailbox with dummy emails**; sends the offer to a second test mailbox after a click | Microsoft Graph on M365 shared mailboxes: read only, limited to named boxes; reply "Send As" pricing@; drafts only, a person presses Send |
| `use("downloads")` | Saves Excel / CSV / PDF | Normal browser download |
| `use("permissions")` | User allows the mail connection | Not needed (access given centrally) |

Test mailbox addresses are set in two constants (`IBX_PRICING`, `IBX_SALES`), shown as placeholders in this pack.
If these services are missing, the page still opens, shows the sample emails and saves in the browser. So IT can test it offline.

## 8. Security and privacy

- Dummy data only. No real rates, customers, contracts, staff data or mailboxes in the pack.
- No passwords, keys or tokens in the code or data.
- The tool never reads or writes the team's Excel Rate Bank files. Rates live in the tool's own table (rule 40).
- No automatic email: every send needs a person's click.
- The page runs no AI model and sends no data to an AI service at run time.
- In production: buy rates must stay on the server and reach Pricing users only; role switch in the page is not protection.
- "My shift" (active / away time inside the tool) must stay OFF until HR and Legal approve (Egypt Personal Data Protection Law 151 of 2020).
  In the page it is switched off by `const CS_SHIFT_ON=false`: no shift card, no Active / Away columns, no activity recorded or stored. Set it to `true` only after written approval.
- "My status" (Inbox) is different from "My shift": each person presses a button to say where they are (Available, Lunch break, Break, Mission, Coaching, Training, Q meeting) and adds their annual leave plan. Prayer has no status of its own: it is "Break". Nothing is measured from the mouse, keyboard or screen. SLA clocks do not pause for a status. A leave plan is read only by the person, the leads and the person's buddy (the colleague who covers for them); everyone else sees "Away" on the day and no dates. While a person is away, new work that belongs to them goes to their buddy if the buddy is available. A lead can start, end and correct the times of a Q meeting only when the meeting is with them; every change keeps who made it. Switch: `const CS_AVAIL_ON`. It is still staff data about working time, so real use needs a staff notice and HR agreement first.
- Rehearsal controls (offline copy, reset, test email, "Signed in as") sit in one **Demo tools** menu on the Inbox. They are not part of the real tool.

## 9. What we ask from IT (details in the IT Needs Map)

1. Host the tool inside DP World, behind DP World login (Entra ID).
2. Roles from Entra ID security groups (Pricing, Sales, Leads, Network, Ops), not from the email domain. Ops see buying and selling on the handover; sales do not.
3. A database for team data (quotes, cases, feedback, logs) with an audit log.
4. Read-only access to the pricing shared mailboxes and the Rate Bank files, limited to named items (Exchange RBAC for Applications, Graph Sites.Selected).
5. Shared mailboxes: "Send As" for the team and a copy of sent mail saved in the shared box, so the SLA clock can stop.
6. Emails sent to one person directly: an Outlook rule that copies pricing requests to pricing@ (no reading of personal mailboxes).
7. Scheduled jobs (mail listener, month-end copy of the rate rows) on a company service account.
   Also: the automatic reply outside working hours on the pricing shared mailboxes (Exchange automatic reply, or a Power Automate flow so the reply can carry the request number).
8. Security review before any real data; HR and Legal decision on "My shift".
9. Later: rates from NPM (Network Pricing Manager), bookings to CARGOES, a market index feed.

## 10. Hosting options (for IT to choose)

| Option | Fits when |
| --- | --- |
| SharePoint page + SharePoint Lists + Power Automate | Fast start, low code, team-size data |
| Power Apps (Power Platform) + Dataverse | IT prefers low code with stronger roles |
| Azure Static Web App + Azure Functions + Azure SQL | Full control, scale, buy rates kept server side |

## 11. How to test (about 10 minutes)

1. Open `app/DP_World_Platform_DEMO.html` in Chrome or Edge (or the online link).
2. Inbox → open request Q-1002 → **Price it** → step 1 shows the rates → **Next** to step 2 (profit and checks) → **Next** to step 3 → **Send offer to sales**. Back in the Inbox the request is under **Submitted** with the clock stopped. (The offline copy of the emails loads by itself; it is also under **Demo tools**.)
3. Rates & offer: step 1 the route and the rate cards; step 2 buy / profit / sell and the checks; step 3 the offer email. "Alternatives" and "Truck all the way" open with a click on their title.
4. Switch to **Sales** at the top: buy rates and profit disappear.
5. Inbox: reassign a request, open Team KPIs, change an SLA in Mailboxes & SLA.
6. Rates Hub → Carrier offers: drop an Excel or PDF offer, see the rows it finds.
7. Run the scripts in section 12 and reload the page.

Tested on 24 Nov 2026: all menu screens open with no errors; the scripts give back the same 164 rates, 3 reefer
rates, 24 import rates, 125 requests and 36 bookings.

## 12. Scripts (Python 3 + openpyxl, no network)

```
cd scripts
# Excel → data file (reads only the named sheets, never writes to the Excel files)
python3 ratebank_to_data.py "../data/Demo Rate Bank Export (dummy data).xlsx" "../data/Demo Rate Bank Import (dummy data).xlsx" ../data/demo_data.json
# data file → page (replaces only the const DATA line)
python3 inject_data.py ../app/DP_World_Platform_DEMO.html ../data/demo_data.json
# page → data file, and data file → dummy Excel
python3 extract_data.py ../app/DP_World_Platform_DEMO.html ../data/demo_data.json
python3 make_dummy_ratebank.py ../data/demo_data.json ../data
# dummy last-month rates for the rate history arrows (run after ratebank_to_data.py, before inject_data.py)
python3 make_dummy_history.py ../data/demo_data.json
# dummy LCL rates from a few NVOCCs (same place in the order)
python3 make_dummy_lcl.py ../data/demo_data.json
```

## 13. Known limits of the prototype

- Menu (pricing): Inbox, Rates & offer (with Alliance loops), Offers & feedback, Rates Hub (with Trucking rates), Overview, Help & settings. Sales: Inbox, Find a rate (with Alliance loops), My offers & feedback, Trucking rates, Help. The map shows only on Rates & offer, Alliance loops, Overview and Customer requests.
- One HTML page; roles are a switch, not real security.
- Inbox cases (owner, SLA clock, history) live in each browser, not shared.
- Sample emails and dummy data only; no connection to DP World systems.
- Map distances and transit days are estimates for planning, not carrier schedules.
