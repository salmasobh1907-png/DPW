# Business scope: pricing automation (DP World Platform)

Prepared by Salma Ismail (Sobh), Ocean Freight Pricing, for IT, as action item 1 of the kickoff discussion.
Author: Salma Ismail (Sobh), Ocean Freight Pricing, DP World Egypt. Prototype and every example in this pack use dummy data.

IT asked for five things: the current workflow, the business requirements, the pricing evaluation criteria, the approval process, and the rate source integration requirements. In this pack the rates live in the tool's own table, called the Rates Hub. They are sections 2 to 6. Each one points to where the detail already is in this pack.

## 1. Objective

Sales read and use the available rates themselves, so routine requests no longer wait for the Pricing team. Pricing keeps the rates, the profit and the exceptions.

What "done" looks like:

- A carrier offer that arrives by email becomes Rates Hub rows without retyping.
- A sales person finds a valid selling rate for a lane in under a minute, and sends it to the customer.
- Every request and every quote has one reference number, an owner and a time.

## 2. Current workflow

The full workflow is in the prototype: Help › Task guide (17 topics: a 10-minute tour, 15 tasks and a "where things are" list; 93 steps, each with the role that does it). The main flow:

| # | Step | Who | Today | In the tool |
|---|---|---|---|---|
| 1 | Request arrives | Sales, network office, customer | Email to the pricing mailbox | Inbox: number, owner, clock |
| 2 | Acknowledge | Pricing | Typed by hand | Automatic reply outside working hours |
| 3 | Check the rates we have | Pricing | Excel sheets and old emails | Rates & offer |
| 4 | Ask the lines, follow up | Pricing | Emails | Ask carriers; waiting list |
| 5 | Carrier answers | Line | Email, Excel or PDF | Carrier offers: rows read by rules |
| 6 | Put the rate in the Rates Hub | Pricing | Typed by hand | Same row updated, or a new row |
| 7 | Offer: buy + profit = sell | Pricing | Typed by hand | Rates & offer, step 2 and 3 |
| 8 | Won or lost | Sales | Email | Offers & quotes, with the reason |
| 9 | Booking and handover to ops | Pricing, Ops | Email table | Handover to ops |
| 10 | Documents from the line | Ops | Emails and reminders | Carrier documents |

Screens and their data: `TAB_MAP.csv`. Every data source and who owns it: `docs/DATA_SOURCES.csv`.

## 3. Business requirements

| # | Requirement | Detail |
|---|---|---|
| R1 | One web application inside DP World | Company sign-in; no data outside DP World |
| R2 | Roles | Pricing, Sales, Leads, Ops, Network. Sales work with selling rates (what goes to the customer); buying rates and profit are for pricing and ops |
| R3 | Read the pricing mailboxes | Read only, named shared mailboxes. The tool never sends an email: it opens a draft and a person sends |
| R4 | Carrier offer to Rates Hub rows | From email text, Excel and PDF |
| R5 | One reference number | Per request and per quote, kept from the first email to the booking |
| R6 | Working-time clock | Sunday to Thursday, Egypt time; response time per request and per person |
| R7 | Audit trail | Who changed what and when: rates, quotes, handovers |
| R8 | Sales self-service | Find a rate, send the offer, mark won or lost with the reason |
| R9 | Handover to ops and carrier documents | Booking number, E-Quotation number, cut-offs, documents and escalation |
| R11 | Request template | Sales, commercial and network offices send a rate request in fixed lines (customer, POL, POD, equipment, commodity, and the optional ones). Internal requests are made inside the tool, not in Outlook. An incomplete request goes back to the requester inside the tool, with what is missing |
| R10 | Reports | Carrier scorecard, weekly report, hit ratio, lost reasons |

The rule behind each screen is in `README.md`, section 6 (rules 1 to 51).

## 4. Pricing evaluation criteria

How a rate is chosen and how the selling rate is built. These are rules, written so that software can apply them.

1. **Lowest rate = standard dry rates only.** A row with a contract type (special, spot, reefer, DG, named customer, volume) is not used for the lowest rate.
2. **Validity.** A rate with no validity is kept in the Rates Hub as TBA, highlighted, and the tool warns before it is quoted: the carrier is asked to confirm the validity, or to say the rate is for this request only. A spot rate is valid for that sailing only. A rate that ends before the vessel sails needs the carrier's confirmation.
3. **Suspended carriers** on a lane are not shown as an option there, until the carrier sends an update or announcement that the service works again.
4. **Terminal.** Where a port has two terminals, the rate shows the terminal and the DP World terminal comes first.
5. **Profit.** No lane has a fixed number. The profit comes from the gap to the other carriers and from the market level: low where the rates are low, higher where the gap is wide.
6. **Profit is on ocean freight only.** THC, B/L, telex and local charges pass at cost.
7. **Every quote shows buy, profit and sell** to pricing; sales see sell only.
8. **Other things compared:** transit time, free time, transhipment, and the carrier's record (scorecard).

## 5. Approval process

**There is no fixed minimum profit.** The profit depends on the lane: on the level of the carriers' rates and on the market. Where rates are low, the profit is low (the China lanes are an example); where the gap between carriers is wide, the profit is higher. The pricing person who handles the request sets it, from the rates in front of them. The tool shows the gap to the other carriers so the number is not a guess.

The controls that exist:

- Pricing sets the profit and sends the offer to sales. An offer with no profit typed is not sent.
- Sales see the selling rate only, and send the offer to the customer.
- A special or spot rate is labelled as such on the offer.
- A handover is not sent without a booking number and an E-Quotation number; ops accept it or send it back.
- A rate is changed or removed only with a reason, and the change is logged.

**Sales self-service.** On a lane where the Rates Hub has a rate that is valid and correct, sales send the selling rate to the customer without going back to pricing. Sales come to pricing when there is no valid rate, when the rate is special or spot, or when the customer asks for a lower price.

## 6. Rates Hub integration requirements

**The Rates Hub is built inside the tool.** It is one table of rates that the tool owns. It is filled in two stages.

**Stage 1, once: the starting rates.** Pricing enters the rates that are valid today, as the reference the tool starts from. After that nobody retypes rates.

**Stage 2, every day: rates come from the carriers' emails.** When a carrier sends an offer (email text, Excel or PDF), the tool reads the rows and puts them in the same table, under these conditions:

| # | Condition | What the tool does |
|---|---|---|
| 1 | The row has a carrier, a POL, a POD and at least one rate | Otherwise it is not loaded |
| 2 | One side is an Egyptian port (POL for export, POD for import) | Otherwise it is not loaded |
| 3 | The carrier already has a row for the same POL, POD and contract type | That row is updated; no second row |
| 4 | It is a new lane for that carrier, or a rate for another month | A new row is added. Rates for next month are filed under next month and are used from its first day; this month's rows are not touched |
| 5 | A cell is empty in the offer | The filled cell in the table is kept |
| 6 | The offer has no validity date | The row is loaded with validity TBA, highlighted. Pricing is warned before quoting it; sales do not see it. A ready draft asks the carrier for the validity, or to confirm the rate is for this request only |
| 7 | The carrier calls the rate spot | Valid for that sailing only |
| 8 | Transit time, free time or THC is missing | Same as the validity: the cell shows TBA, the rate is highlighted, the tool warns before it is quoted, a draft goes back to the carrier, and the answer completes the same row |
| 9 | A person confirms | Nothing is saved before pricing presses "Add to Rates Hub" |
| 10 | Every load | Logged: who, when, which email, what changed |

**Checks before and after a load.**

- Before saving, the tool shows what the offer changes: new lanes, and each price change with the old number, the new number, the difference and the percentage. A change of more than 20% is marked and asks for a confirmation, because it is often a reading or typing mistake.
- One button undoes the last load: every row it changed goes back and the rows it added are removed.

**Destination local charges.** For some destinations the requester asks what the consignee pays on arrival. The carrier sends these as its own sheet, and it is passed on unchanged: the tool will keep the carrier's sheet per carrier and port and attach it to the offer as it is. Not built yet; the sheets come when the official work starts.

**How each carrier sends its rates.** Carriers differ: a monthly Excel sheet with every lane, a PDF quotation with a quotation number whose price holds for hours, or rates typed in the email. The tool keeps this per carrier, shows it when an offer is read, treats an hours-only price as spot, and keeps the carrier's quotation number on the row.

**Dictionary.** Carriers write the same thing in different words ("40HQ", "Dest", "Jedda", "Ain Sokhna"). The tool keeps a dictionary of column names, port names and carrier names. A word it does not know is asked once and kept, so reading gets better with use. It is a look-up table, not a model.

**Stage 1 in practice.** The starting rates are pasted in as one table copied from Excel (columns found by their header). The tool shows how many rows are new, how many change a price, and each row it will not load with the reason, before anything is saved.

**What needs a person, at a glance.** The top of the Rates Hub counts, live: rows with missing information (TBA), rows that end within 7 days, expired rows, destinations with no rate for next month yet, and suspended carriers. Each number opens its rows.

**Renewing a month.** One email per carrier, not one per lane: each carrier's request lists every lane of that carrier whose rate has ended or ends soon. The carrier's answer is read back and updates all those rows together.

Other requirements:

- **Fields.** Export: carrier, POL, POD, 20' and 40' rate, reefer rates, currency, valid until, transit days, transhipment port, THC 20' and 40', free time, contract type, comment. Import: carrier, POL, POD, rates, currency, valid until, free time, comment.
- **Writing.** Pricing group only. A rate can also be added, edited or removed by hand, with a reason.
- **For IT.** One database table behind an API (list, add, update, delete), with the audit trail.
- **History.** A read-only copy of the rows at each month end, to show how each rate moved.
- **NPM.** NPM can fill the same table, or receive the monthly buy rates from it. The screens do not change with the source. To learn from the NPM team: which Egypt rates NPM holds today, and whether it has an API.
- **The team's Excel rate files** are never opened by the tool. It cannot read, change or delete anything in them.

## 7. Points for IT to decide

1. **Reading emails: rules or an LLM.** The prototype reads carrier emails with plain rules (keywords and table layouts), with no model call. The kickoff asks to explore an LLM. If one is used: which model, hosted where, what data may be sent to it, and a person still confirms the rows before they are saved.
2. **Hosting, sign-in and data store**: `docs/IT_Needs_Map.html`.
3. **Three libraries** (pdf.js, SheetJS, jsPDF) to be hosted inside DP World.

## 8. What the prototype does now, beyond what was shown at the kickoff

At the kickoff the prototype read carrier offers, compared rates and built an offer. It now covers the work from the request to the documents after sailing. Each item works in the prototype with dummy data; the rule for each is in `README.md`, section 6.

**Requests and the Inbox**

- One Inbox for every email: each is a request with one number, an owner and a clock in working hours.
- A request with several parts (FCL, LCL, EXW pickup, trucking, air) is answered part by part.
- Request form for sales and commercial, inside the tool; an incomplete request goes back inside the tool with what is missing.
- Automatic reply outside working hours, with Egypt time and the weekend.
- "My status" (available, break, mission, training, meeting, leave) and a buddy who gets the requests.
- "My day": what needs each person now, from plain rules.
- One search box: requests, quotes, lanes, customers, glossary.
- Mailbox trail, for the leads only: who opened a request, who took it, who returned it and why, with the SLA time left at each step.

**Pricing and the offer**

- Rates & offer in three steps: the rates, buy + profit = sell, the email.
- No fixed profit: suggested from the gap to the other carriers; an offer is not sent with no profit typed.
- A lane with no valid rate: nearest ports with rates, and the request to the carriers.
- Next month's rates not published yet: the reply for the requester and a reminder.
- Rate validity checked against the vessel sailing date.
- Re-quote from an old quote; lost quotes with the reason and the competitor price.
- LCL per W/M from the NVOCCs that do LCL; free time calculator; email templates in English and Arabic.

**Rates Hub**

- The tool's own rate table: add, edit, remove, each with a reason and a log.
- Carrier offers load into it: same lane updates the row, a new lane adds one.
- Missing items (validity, transit, THC, free time) show TBA, with a draft to the carrier; the answer completes the row; a warning shows before such a rate is quoted.
- Old price against new price before saving; changes of more than 20% ask first; undo of the last load.
- Many rows pasted from Excel in one go, checked before loading.
- "Needs you": live counts of what must be fixed or renewed; one renewal email per carrier.
- Suspended carriers come back only on the carrier's announcement.

**Booking, handover and operations**

- Handover to ops in the team's table: booking number, E-Quotation number, buying and selling, scope.
- Cut-offs from the booking confirmation, with a warning when one passes.
- One email to the shipper: booking confirmation, cut-offs and the request for the SD.
- Ops accept or send back; ops tick "shipment created"; ops add a booking they made directly.
- Import handover.

**Carrier documents**

- Per booking: who to ask at the carrier for each document, and who to escalate to when it is late.
- After sailing: scanned B/L and invoices, payment proof, then the telex release.
- A booking amended, rolled or cancelled by the line: the shipper and the requester are told.
- Carrier contacts by department, learned from the carrier's emails.

**Customers and management**

- Customer card and key-account profiles (agreed lanes, tenders, committed volume).
- Carrier scorecard, weekly report, hit ratio and lost reasons.
- Change log: who did what and when.

**Help**

- Task guide: 17 tasks of the job step by step, with the role and the screen for each step.
- Ask the guide: a question in English, Arabic or Franco is matched by its words to the task guide and the glossary. Plain word matching, no AI. When nothing is found the user opens a ticket; the leads answer it in the tool.

**Request flow**

- A request with mandatory fields missing stays pending and its clock stops until the requester completes the same request.
- Reefer shipments: the handover asks whether a genset (G-set) is needed; when it is, the extra fee must be written.
- Sales see the status of each request they sent: received, being priced, waiting for the carrier, offer sent.
- When the Rates Hub holds a valid rate, one press prepares the offer. With a target rate the tool shows the room to the target, or says the target cannot be met and by how much.
- Glossary in English and Arabic, a guided tour, and a backup file of everything the browser holds.

**Smart help (plain rules, no AI)**

- Smart pick: each carrier on a lane gets a score from price, transit, free time, how complete and how long the rate is valid, its service and its record; the reasons for and against are shown.
- Smart profit: a suggested profit from the gap to the next carrier and the market level, with the ceilings (next carrier, competitor price, customer target) and the floor.
- Smart brief on each request: best-fit carrier, service, terminal and THC, profit, and what to watch; when the lane has no complete rate, who to ask.
- My day says what to do first: requests that can be answered now from the Rates Hub, who to ask, cut-offs due, terminals to place.

**Terminals, local charges, services and carriers**

- Carrier → terminal table for the Egyptian ports; rates show the terminal; a rate loading at RSCT carries a red label for information only.
- Local charges table: THC fills from it when the rate does not state it.
- List of services per carrier (rotation, frequency), added from Excel; carrier cards with what the data says about each line.
- Dictionary of port spellings and codes, countries, incoterms, equipment, IMDG classes, currencies and carrier announcement types.

**Proof before go-live**

- `docs/Data_Dictionary.md`: the exact meaning of every figure, and the owner and review date of each table.
- `docs/Proof_Plan.md` and `proof/`: backtest on past quotes, reconciliation quote → booking → invoice by reference number, and a golden test set, to run on real data inside DP World.

## 9. What IT receives with this document

| File | What it is |
|---|---|
| `app/DP_World_Platform_DEMO.html` | The working prototype, one file, dummy data |
| `README.md` | Architecture, data model, the 101 business rules |
| `TAB_MAP.csv` | Every screen: source, effect, storage, production need |
| `docs/DATA_SOURCES.csv` | Data sources register |
| `docs/IT_Needs_Map.html` | What each task needs from IT |
| `docs/Data_Dictionary.md` | One page: definitions, table owners, review dates, reference number |
| `docs/Proof_Plan.md` | How to prove the rules on real data, what IT must provide, pass marks |
| `proof/` | The rules as plain functions, backtest, reconciliation, 32 golden tests, empty templates |
