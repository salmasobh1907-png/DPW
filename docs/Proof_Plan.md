# Proof plan: showing the tool is right on real data, inside DP World

Purpose: before go-live, prove with past cases that the rules pick the right carrier, cost and profit. No new screens.
What is in this repository: the method, empty templates, the scripts, and invented data that shows the scripts run.
What is not: any real rate, customer, email, invoice or booking. Real files stay on DP World systems. The team's Excel rate files are not a source and are not touched.

## 1. Sources (rawest first)

| File to fill (template in `proof/templates/`) | Raw source | Who can export it |
|---|---|---|
| `rate_snapshots.csv` | The original carrier offer emails in the shared mailboxes: every rate the pricer had on the day of each quote | IT (Microsoft Graph, read only) or Pricing by hand |
| `quotes.csv` | The quotes sent to customers, with the answer | Pricing / Sales |
| `bookings.csv` | Booking records in the operations system | Ops |
| `invoice_lines.csv` | Carrier invoices, one line per charge | Finance |

Charge types in `invoice_lines.csv`: ocean, surcharge, thc, bl, telex, local, demurrage, detention, storage.

## 2. Backtest (last 6 months of quotes)

`python3 proof/backtest.py <folder with the real CSV files>`

For each quote the script takes the rates the pricer had that day, applies the rules in `proof/rules.py`, and compares with the carrier that was quoted:

- **match**: same all-in cost (within USD 5);
- **tool cheaper**: the rules find a lower all-in cost, with the saving in USD;
- **pricer quoted an excluded row**: the quoted row was special, TBA, expired or suspended;
- **pricer cheaper**: should not happen on the same rows; it points to a data error.

It prints the share of quotes where the tool matches or beats the pricer, and writes `backtest_result.csv` with one line per quote.

## 3. Reconciliation by reference number

`python3 proof/reconcile.py <folder>`

Joins quote → booking → invoice lines. Prints the invoice match rate and the gap (invoiced minus quoted) split into: missed surcharge, D&D, local charge, ocean rate changed. Writes `reconcile_result.csv`.

## 4. Golden test set

`python3 proof/golden_test.py <cases file>`

`proof/dummy/golden_cases.json` holds 32 invented cases, one per rule, each with its right answer worked out by hand. The real set is 30 to 50 past cases chosen by Pricing, written in the same format, kept inside DP World and run on every change. A change that breaks a case does not go live.

## 5. What IT must provide

1. Read-only access (Microsoft Graph) to the pricing shared mailboxes, for the carrier offer emails of the last 6 months.
2. An export of sent quotes with: reference number, date, customer, POL, POD, equipment, quantity, quoted carrier, buy per charge, sell, status, lost reason.
3. An export of bookings with: booking number, quote reference number, carrier, ETD.
4. An export of carrier invoice lines with: booking number, invoice number, charge type, amount, currency.
5. One reference number that links the four (see `docs/Data_Dictionary.md`). Where old records lack it, a matching table built once.
6. A folder on a DP World system where these files live and the scripts run. Nothing is copied out.

## 6. Managers' test with real data

The app keeps what is loaded in the browser of the computer it runs on. Nothing is sent anywhere.

1. Open `app/DP_World_Platform_DEMO.html` from a local folder on a DP World computer.
2. Rates Hub › Rate Data Base › remove the sample rows. Rates Hub › Load rates › paste the current carrier rates from Excel, check the preview, save.
3. Rates Hub: load the carrier → terminal list, the local charges and the list of services.
4. Work 10 live requests in the tool next to the normal way. Note, for each: carrier picked, cost, profit, and any rule that looked wrong.
5. Do not commit, upload or share the page after loading. To clear the computer: Rates Hub › Start again from the sample rows.

## 7. What proves it without us

| Proof | Pass |
|---|---|
| Golden test set | 100% of the real cases pass |
| Backtest | Tool matches or beats the pricer on at least 90% of compared quotes; every "pricer cheaper" line explained |
| Invoice match rate | Reported with the gap by cause; target agreed with Finance after the first run |
| Blind review | A second pricer decides 20 random cases without seeing the tool's answer (`proof/templates/blind_review.csv`); agreement on carrier in at least 18 of 20, every difference explained |
| Shadow month | One month next to the normal work: no breach of a hard rule (special or TBA row as lowest, suspended carrier shown, profit on a local charge, flat profit); matches or beats the pricer on at least 90%; no quote sent from the tool without a person |
| Finance sign-off | "The profit the tool reports for <month> agrees with the invoiced figures within USD ____ per booking. Name, date, signature." |

Results on the invented data in this repository (they only show that the scripts run): golden set 32 of 32; backtest 92% match or beat on 38 compared quotes; reconciliation 3 of 19 bookings within USD 5.
