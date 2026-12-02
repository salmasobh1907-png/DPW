"""Reconciliation by reference number: quote <-> booking <-> carrier invoice.

Usage: python3 proof/reconcile.py <data folder>     (default: proof/dummy)
Needs quotes.csv, bookings.csv, invoice_lines.csv. Writes reconcile_result.csv there.
The gap is invoiced cost minus quoted cost, split by cause.
"""
import sys, csv, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from io_util import read, pct

CAUSE = {"ocean": "ocean rate changed", "surcharge": "missed surcharge", "thc": "local charge",
         "bl": "local charge", "telex": "local charge", "local": "local charge",
         "demurrage": "D&D", "detention": "D&D", "storage": "D&D"}
TOL = 5

def main(folder):
    quotes = {q["quote_ref"]: q for q in read(folder, "quotes.csv")}
    books = read(folder, "bookings.csv")
    inv = collections.defaultdict(list)
    for l in read(folder, "invoice_lines.csv"):
        inv[l["booking_no"]].append(l)
    out, n, tot = [], collections.Counter(), collections.Counter()
    for b in books:
        q = quotes.get(b["quote_ref"])
        if not q:
            n["booking with no quote"] += 1; continue
        lines = inv.get(b["booking_no"])
        if not lines:
            n["booking with no invoice"] += 1; continue
        n["matched"] += 1
        quoted = float(q["quoted_all_in"])
        by = collections.Counter()
        for l in lines:
            by[l["charge_type"].strip().lower()] += float(l["amount_usd"])
        invoiced = sum(by.values())
        gap = invoiced - quoted
        split = collections.Counter()
        qd = {"ocean": float(q["quoted_ocean_total"] or 0), "surcharge": float(q["quoted_surcharges_total"] or 0),
              "local": float(q["quoted_local_total"] or 0)}
        got = collections.Counter()
        for k, v in by.items():
            got["ocean" if k == "ocean" else "surcharge" if k == "surcharge" else "dnd" if CAUSE.get(k) == "D&D" else "local"] += v
        split["ocean rate changed"] = got["ocean"] - qd["ocean"]
        split["missed surcharge"] = got["surcharge"] - qd["surcharge"]
        split["local charge"] = got["local"] - qd["local"]
        split["D&D"] = got["dnd"]
        ok = abs(gap) <= TOL
        n["invoice equals quote"] += ok
        for k, v in split.items():
            if abs(v) > 0.5: tot[k] += v
        out.append([b["quote_ref"], b["booking_no"], "%g" % quoted, "%g" % invoiced, "%g" % gap] + ["%g" % split[k] for k in ("ocean rate changed", "missed surcharge", "local charge", "D&D")])
    with open(os.path.join(folder, "reconcile_result.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["quote_ref", "booking_no", "quoted_cost", "invoiced_cost", "gap", "ocean rate changed", "missed surcharge", "local charge", "D&D"])
        w.writerows(out)
    m = n["matched"]
    print("Bookings: %d · matched to a quote and an invoice: %d · no quote: %d · no invoice: %d" % (len(books), m, n["booking with no quote"], n["booking with no invoice"]))
    print("Invoice match rate (within USD %d): %d of %d (%s)" % (TOL, n["invoice equals quote"], m, pct(n["invoice equals quote"], m)))
    print("Gap by cause (USD, invoiced minus quoted):")
    for k in ("missed surcharge", "D&D", "local charge", "ocean rate changed"):
        print("  %-20s %g" % (k, tot[k]))
    return n, tot

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "dummy"))
