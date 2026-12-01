"""The pricing rules as plain functions, so they can be tested and run on past quotes.

No model calls. Definitions follow docs/Data_Dictionary.md.
Money in USD. Dates as YYYY-MM-DD text. Ocean, surcharges and THC are per container;
B/L fee and telex are per B/L (one per shipment).
"""
import math

SUSPENDED = {"Jebel Ali": {"Sea Glory", "LATT", "Cordelia"}}
FLOOR = 30          # smallest profit the rule proposes, unless the cap is lower
KEEP = 0.6          # share of the gap to the next carrier kept as profit


def num(v):
    """'' or None -> None; anything else -> float."""
    if v is None or str(v).strip() == "":
        return None
    return float(v)


def why_not(row, quote_date, pod=None):
    """Return '' when the row may be the lowest rate, or the reason it may not."""
    pod = pod or row.get("pod", "")
    if row.get("carrier") in SUSPENDED.get(pod, ()):
        return "suspended on this lane"
    if str(row.get("contract_type", "")).strip():
        return "not a standard rate"
    if not str(row.get("valid_to", "")).strip():
        return "no validity date (TBA)"
    if row["valid_to"] < quote_date:
        return "expired"
    if str(row.get("valid_from", "")).strip() and row["valid_from"] > quote_date:
        return "not valid yet"
    if num(row.get("ocean")) is None:
        return "no ocean rate"
    if num(row.get("thc")) is None:
        return "THC missing (TBA)"
    return ""


def per_container(row):
    """Buy cost of one container without the per-B/L fees."""
    return num(row["ocean"]) + (num(row.get("surcharges")) or 0) + num(row["thc"])


def shipment_cost(row, qty):
    """All-in buy cost of the whole shipment."""
    return qty * per_container(row) + (num(row.get("bl")) or 0) + (num(row.get("telex")) or 0)


def rank(rows, quote_date, qty=1, pod=None):
    """Rows that may be quoted as standard, cheapest all-in first. Ties: lower ocean, then name."""
    ok = [r for r in rows if not why_not(r, quote_date, pod)]
    return sorted(ok, key=lambda r: (shipment_cost(r, qty), num(r["ocean"]), r["carrier"]))


def r5(v):
    return int(math.floor(v / 5 + 0.5)) * 5


def profit(pick, ranked, qty=1, key_account=False, lost_on_price=False, urgent=False,
           competitor=None, target=None):
    """Profit per container, added on ocean freight only.

    Returns (profit or None, reasons). None means there is no basis: the pricer decides,
    the rule never falls back to a flat figure.
    competitor / target are all-in sell prices per container, when known.
    """
    buy = per_container(pick)
    dearer = sorted({per_container(r) for r in ranked
                     if r["carrier"] != pick["carrier"] and per_container(r) > buy})
    why, caps = [], []
    if not dearer:
        return None, ["no dearer carrier on the lane: no basis for a rule"]
    gap = dearer[0] - buy
    m = gap * KEEP
    why.append("next carrier is %g dearer: keep 60%%" % gap)
    caps.append(gap - 5)
    if key_account:
        m *= 0.85; why.append("key account: 15% less")
    if qty >= 5:
        m *= 0.9; why.append("5 containers or more: 10% less")
    if lost_on_price:
        m *= 0.85; why.append("lost on price before: 15% less")
    if urgent:
        m *= 1.1; why.append("urgent: 10% more")
    if competitor is not None:
        caps.append(competitor - 5 - buy)
    if target is not None and target - buy > 0:
        caps.append(target - buy)
    pos = sorted(c for c in caps if c > 0)
    cap = int(math.floor(pos[0] / 5)) * 5 if pos else None
    m = r5(m)
    floor = min(FLOOR, cap) if cap is not None else FLOOR
    if m < floor:
        m = floor; why.append("raised to the floor")
    if cap is not None and m >= cap:
        m = cap; why.append("held under the cap")
    return m, why


def decide(rows, quote_date, qty=1, pod=None, **kw):
    """What the rules pick for one request."""
    ranked = rank(rows, quote_date, qty, pod)
    if not ranked:
        return {"carrier": None, "note": "no standard valid complete rate"}
    pick = ranked[0]
    p, why = profit(pick, ranked, qty, **kw)
    out = {"carrier": pick["carrier"], "terminal": pick.get("terminal", ""),
           "all_in_shipment": shipment_cost(pick, qty), "buy_ocean": num(pick["ocean"]),
           "profit": p, "why": why}
    if p is not None:
        out["sell_ocean"] = num(pick["ocean"]) + p
    return out
