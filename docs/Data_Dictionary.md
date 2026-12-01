# Data dictionary (one page)

Owner of this page: Salma Ismail (Sobh), Pricing. Review: every 3 months, or when a rule changes.
Money in USD. Ocean freight, surcharges and THC are per container. B/L fee and telex are per B/L (one per shipment).

## Terms

| Term | Exact definition | Coded in |
|---|---|---|
| Standard rate | A Rates Hub row with an empty Contract Type. Special, spot, reefer, DG, named customer and volume rows are not standard. | `proof/rules.py` `why_not` |
| Complete rate | Has a validity end date, an ocean rate and a THC. A row with one of these missing is TBA. | `why_not` |
| Valid rate | Valid from ≤ quote date ≤ valid to. A spot rate is valid for its sailing only. | `why_not` |
| Suspended carrier | Jebel Ali: Sea Glory, LATT, Cordelia, until the carrier announces the service is back. | `SUSPENDED` |
| All-in buy cost (shipment) | containers × (ocean + surcharges not included in the ocean rate + THC) + B/L fee + telex. | `shipment_cost` |
| Lowest rate | The standard, complete, valid row of a carrier that is not suspended, with the smallest all-in buy cost for the shipment. Same cost: the lower ocean rate first. | `rank` |
| Buy | The ocean rate of the chosen row, per container. | `decide` |
| Profit | Added per container on ocean freight only. 60% of the gap to the next dearer carrier (per container, all-in); less 15% for a key account, less 10% for 5 containers or more, less 15% when the lane was lost on price, plus 10% when urgent; kept USD 5 under the next carrier, under a known competitor price and inside the customer's target; never under USD 30 unless the cap is lower. One carrier only: no figure, the pricer decides. Never a flat amount. | `profit` |
| Sell | Buy + profit, per container. THC, B/L, telex and local charges pass at cost. | `decide` |
| Quote | One offer sent to a customer under one reference number. A re-quote keeps the number and adds a version. | Quotes table |
| Won | The customer confirmed and a booking number exists for the quote. Date of won = date of the booking. | Quotes + bookings |
| Lost | The customer declined, or the quote passed its validity with no booking. A reason is required. | Quotes table |
| Open | Sent, still valid, no answer yet. Not counted in the hit ratio. | Quotes table |
| Hit ratio | Won ÷ (won + lost), by quote date, per month. Open quotes are left out. | Overview |
| Invoice match | Invoiced cost of a booking is within USD 5 of the quoted all-in buy cost. | `proof/reconcile.py` |

## Two differences to close in the app before go-live

The demo app ranks carriers and reads the profit gap on the **ocean rate**. This page defines both on the **all-in cost**. The proof scripts follow this page. Until the app reads surcharges as separate lines, the two can differ on a lane where a surcharge or a THC changes who is lowest (golden cases G02, G03, G27, G28).

## Tables: owner and review

| Table | What it holds | Owner | Review |
|---|---|---|---|
| Rates Hub | Carrier rates: the only master for rates | Pricing | When each rate ends; open TBA rows weekly |
| Local charges | THC, B/L, telex per carrier, port and terminal | Pricing | Monthly, and on each carrier notice |
| Free time and D&D | Free days and daily rates per carrier | Pricing | Monthly |
| Carrier → terminal | Where each carrier loads in each Egyptian port | Pricing | Every 3 months, and on each carrier notice |
| Services | Service, rotation, frequency, transit days | Pricing | Every 2 weeks |
| Dictionary | Port, carrier, equipment and charge words | Pricing | When a new word is not understood |
| Requests | One row per customer request, with the reference number | Pricing leads | Daily (the Inbox) |
| Quotes | Offers sent, buy, profit, sell, won or lost, reason | Pricing + Sales | Weekly |
| Handovers and bookings | Booking number, E-Quotation number, cut-offs | Pricing + Ops | Per booking |
| Carrier invoices | Invoiced lines per booking | Finance | Monthly, for the reconciliation |

## Reference number

One number follows a request from the first email to the invoice: request `Q-<number>` → quote `Q-<number>` (+ version) → booking number → invoice number. The reconciliation joins on the quote reference and the booking number.
