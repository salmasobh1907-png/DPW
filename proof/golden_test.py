"""Golden test set: cases with a known right answer, run on every change.

Usage: python3 proof/golden_test.py <cases file>    (default: proof/dummy/golden_cases.json)
Exit code 1 when a case fails. The real set (30 to 50 past cases) is kept inside DP World
and run the same way; the file in this repo holds invented cases only.
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
import rules

def main(path):
    cases = json.load(open(path, encoding="utf-8"))
    bad = 0
    for c in cases:
        d = rules.decide(c["rows"], c["quote_date"], c.get("qty", 1), c.get("pod"), **c.get("flags", {}))
        fails = []
        for k, want in c["expect"].items():
            if k == "excluded":
                for car, why in want.items():
                    row = [r for r in c["rows"] if r["carrier"] == car][0]
                    got = rules.why_not(row, c["quote_date"], c.get("pod"))
                    if got != why: fails.append("%s excluded: want %r, got %r" % (car, why, got))
            elif d.get(k) != want:
                fails.append("%s: want %r, got %r" % (k, want, d.get(k)))
        print(("PASS " if not fails else "FAIL ") + c["id"] + " · " + c["rule"] + ("" if not fails else " · " + "; ".join(fails)))
        bad += bool(fails)
    print("%d cases · %d passed · %d failed" % (len(cases), len(cases) - bad, bad))
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "dummy", "golden_cases.json")) else 0)
