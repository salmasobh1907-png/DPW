"""Backtest: what the rules would have picked on past quotes, against what was quoted.

Usage: python3 proof/backtest.py <data folder>      (default: proof/dummy)
Needs quotes.csv and rate_snapshots.csv in the folder. Writes backtest_result.csv there.
A rate snapshot is every carrier rate the pricer had on the day of the quote,
taken from the original carrier offer emails, not from a hand-copied sheet.
"""
import sys, csv, os, collections
sys.path.insert(0, os.path.dirname(__file__))
import rules
from io_util import read, pct

TOL = 5   # USD per shipment: differences up to this count as the same cost

def main(folder):
    quotes, snaps = read(folder, "quotes.csv"), read(folder, "rate_snapshots.csv")
    by_ref = collections.defaultdict(list)
    for s in snaps:
        by_ref[s["quote_ref"]].append(s)
    out, n = [], collections.Counter()
    for q in quotes:
        rows, qty = by_ref.get(q["quote_ref"], []), int(q["qty"] or 1)
        if not rows:
            n["no snapshot"] += 1; continue
        d = rules.decide(rows, q["quote_date"], qty, q["pod"],
                         key_account=q.get("key_account") == "yes", urgent=q.get("urgent") == "yes")
        mine = [r for r in rows if r["carrier"] == q["quoted_carrier"]]
        if d["carrier"] is None or not mine:
            n["not comparable"] += 1
            out.append([q["quote_ref"], q["quoted_carrier"], "", d.get("carrier") or "", "", "", "", q["status"], "not comparable"]); continue
        m = mine[0]
        reason = rules.why_not(m, q["quote_date"], q["pod"])
        try:
            pc = rules.shipment_cost(m, qty)
        except TypeError:
            pc = None
        tc = d["all_in_shipment"]
        if reason:
            verdict = "pricer quoted a row the rules exclude: " + reason
        elif pc is None:
            verdict = "not comparable"
        elif abs(pc - tc) <= TOL:
            verdict = "match"
        elif tc < pc:
            verdict = "tool cheaper"
        else:
            verdict = "pricer cheaper"   # cannot happen when both use the same rows: flags bad data
        n[verdict.split(":")[0]] += 1
        n["compared"] += 1
        n["won" if q["status"] == "won" else "lost" if q["status"] == "lost" else "open"] += 1
        out.append([q["quote_ref"], q["quoted_carrier"], "" if pc is None else "%g" % pc, d["carrier"], "%g" % tc,
                    "" if pc is None else "%g" % (pc - tc), "" if d["profit"] is None else d["profit"], q["status"], verdict])
    with open(os.path.join(folder, "backtest_result.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["quote_ref", "quoted_carrier", "quoted_all_in", "tool_carrier", "tool_all_in", "saving_if_tool", "tool_profit_per_container", "status", "verdict"])
        w.writerows(out)
    c = n["compared"]
    saving = sum(float(r[5]) for r in out if r[8] == "tool cheaper")
    print("Quotes: %d · compared: %d · no snapshot: %d · not comparable: %d" % (len(quotes), c, n["no snapshot"], n["not comparable"]))
    print("Tool matches the pricer:        %d (%s)" % (n["match"], pct(n["match"], c)))
    print("Tool finds a cheaper all-in:    %d (%s) · total USD %g" % (n["tool cheaper"], pct(n["tool cheaper"], c), saving))
    print("Pricer quoted an excluded row:  %d (%s)" % (n["pricer quoted a row the rules exclude"], pct(n["pricer quoted a row the rules exclude"], c)))
    print("Pricer cheaper (check the data):%d" % n["pricer cheaper"])
    print("Matches or beats the pricer:    %s" % pct(n["match"] + n["tool cheaper"], c))
    return n

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "dummy"))
