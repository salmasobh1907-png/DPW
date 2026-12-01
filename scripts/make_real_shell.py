"""Build the empty "real" page from the demo page: same screens and rules, no invented rows.

Usage: python3 scripts/make_real_shell.py
Reads  app/DP_World_Platform_DEMO.html
Writes app/DP_World_Platform.html

What is emptied: rates, reefer and import rates, requests, bookings, carrier contacts, rate history,
LCL rows, the sample mailbox, the sample cases and the sample carrier-document emails.
What is kept (public reference, not company data): ports and coordinates, sea routes, the dictionary,
the terminals of the Egyptian ports, the alliance loops, every screen and every rule.
Real rows are loaded in the browser on a DP World computer and stay there. Nothing real is saved in this file.
"""
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "app", "DP_World_Platform_DEMO.html")
OUT = os.path.join(HERE, "..", "app", "DP_World_Platform.html")
s = open(SRC, encoding="utf-8", newline="").read()

m = re.search(r"^const DATA = (.*);\s*$", s, re.M)
d = json.loads(m.group(1))
d.update(rates=[], reefers=[], imports=[], contacts={}, requests=[], bookings=[], mode="live", asof="")
d["health"] = {"rows": 0, "more": 0, "checked": "", "fill": {}, "issues": []}
d["hist"] = {"month": "", "rows": {}}
d["lcl"] = {"providers": [], "rows": []}
for v in d["lanes"].values():
    v.update(rates=0, valid=0, min40=None, min40any=None, cheap=None, carriers=[], months=[], req=0, won=0, teu=0, hist={}, tt={})
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]

def empty_array(src, name):
    """Replace `const NAME=[ ... ];` by `const NAME=[];`, matching brackets outside strings."""
    i = src.find("const " + name + "=[")
    assert i >= 0, name
    j = src.index("[", i); depth = 0; k = j; q = None
    while True:
        c = src[k]
        if q:
            if c == "\\": k += 1
            elif c == q: q = None
        elif c in "\"'`": q = c
        elif c == "[": depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0: break
        k += 1
    return src[:j] + "[]" + src[k + 1:]

for name in ("IBX_OFFLINE", "CS_SEED", "CD_SAMPLES"):
    s = empty_array(s, name)

s = s.replace("<title>DP World Platform Demo", "<title>DP World Platform")
s = s.replace(" · demo with dummy data", "")
open(OUT, "w", encoding="utf-8", newline="").write(s)
print("written", os.path.relpath(OUT), len(s), "characters")
