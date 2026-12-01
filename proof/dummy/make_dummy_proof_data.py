"""Writes the invented data used to show the proof scripts work. No real names, rates or numbers."""
import json, csv, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
D = "2026-12-10"

def R(car, ocean, sur=0, thc=200, bl=0, telex=0, ct="", vt="2026-12-31", vf="2026-12-01", term="", pod="Jeddah"):
    return {"carrier": car, "pol": "Sokhna", "pod": pod, "terminal": term, "contract_type": ct, "valid_from": vf,
            "valid_to": vt, "ocean": ocean, "surcharges": sur, "thc": thc, "bl": bl, "telex": telex}

def C(i, rule, rows, expect, qty=1, pod="Jeddah", **flags):
    return {"id": "G%02d" % i, "rule": rule, "quote_date": D, "qty": qty, "pod": pod, "rows": rows, "flags": flags, "expect": expect}

A, B, X = "Aurora Lines", "Delta Marine", "Orion Lines"
cases = [
 C(1, "Lowest standard rate, profit 60% of the gap", [R(A,1800), R(B,1900)], {"carrier":A,"all_in_shipment":2000.0,"profit":60,"sell_ocean":1860.0}),
 C(2, "A surcharge makes the cheaper ocean rate the dearer all-in", [R(A,1800,sur=250), R(B,1900)], {"carrier":B,"all_in_shipment":2100.0,"profit":90}),
 C(3, "THC changes who is lowest; profit raised to the floor", [R(A,1800,thc=260), R(B,1840,thc=175)], {"carrier":B,"all_in_shipment":2015.0,"profit":30}),
 C(4, "Special contract is never the lowest", [R(A,1500,ct="Special"), R(B,1900), R(X,2000)], {"carrier":B,"profit":60,"excluded":{A:"not a standard rate"}}),
 C(5, "Spot rate is never the lowest", [R(A,1400,ct="Spot"), R(B,1900), R(X,2100)], {"carrier":B,"profit":120,"excluded":{A:"not a standard rate"}}),
 C(6, "Reefer row is never the lowest dry rate", [R(A,1300,ct="Reefer"), R(B,1900), R(X,1950)], {"carrier":B,"profit":30}),
 C(7, "No validity date: TBA, never the lowest", [R(A,1700,vt=""), R(B,1900), R(X,2000)], {"carrier":B,"excluded":{A:"no validity date (TBA)"}}),
 C(8, "Expired rate is out", [R(A,1700,vt="2026-12-05"), R(B,1900), R(X,2000)], {"carrier":B,"excluded":{A:"expired"}}),
 C(9, "Next month's rate is not used yet", [R(A,1700,vf="2027-01-01",vt="2027-01-31"), R(B,1900), R(X,2000)], {"carrier":B,"excluded":{A:"not valid yet"}}),
 C(10, "THC missing: TBA, never the lowest", [R(A,1700,thc=""), R(B,1900), R(X,2000)], {"carrier":B,"excluded":{A:"THC missing (TBA)"}}),
 C(11, "Jebel Ali: Sea Glory is suspended", [R("Sea Glory",1500,pod="Jebel Ali"), R(B,1900,pod="Jebel Ali"), R(X,2000,pod="Jebel Ali")], {"carrier":B,"excluded":{"Sea Glory":"suspended on this lane"}}, pod="Jebel Ali"),
 C(12, "Jebel Ali: LATT and Cordelia are suspended", [R("LATT",1500,pod="Jebel Ali"), R("Cordelia",1600,pod="Jebel Ali"), R(B,1900,pod="Jebel Ali"), R(X,2000,pod="Jebel Ali")], {"carrier":B,"excluded":{"LATT":"suspended on this lane","Cordelia":"suspended on this lane"}}, pod="Jebel Ali"),
 C(13, "Sea Glory is not suspended on another lane", [R("Sea Glory",1500), R(B,1900)], {"carrier":"Sea Glory","excluded":{"Sea Glory":""}}),
 C(14, "RSCT is a label only: no reordering", [R(A,1800,term="RSCT"), R(B,1900,term="DP World Sokhna")], {"carrier":A,"terminal":"RSCT","profit":60}),
 C(15, "One carrier only: no flat profit, the pricer decides", [R(A,1800)], {"carrier":A,"profit":None}),
 C(16, "No standard valid complete rate on the lane", [R(A,1800,ct="Special"), R(B,1900,vt="")], {"carrier":None}),
 C(17, "Gap of 10: profit stays under the next carrier", [R(A,1800), R(B,1810)], {"carrier":A,"profit":5}),
 C(18, "Gap of 20: profit capped at 15", [R(A,1800), R(B,1820)], {"carrier":A,"profit":15}),
 C(19, "Key account: 15% less", [R(A,1800), R(B,1900)], {"profit":50}, key_account=True),
 C(20, "Five containers: 10% less", [R(A,1800), R(B,1900)], {"profit":55,"all_in_shipment":10000.0}, qty=5),
 C(21, "Urgent request: 10% more", [R(A,1800), R(B,1900)], {"profit":65}, urgent=True),
 C(22, "Lost on price before: 15% less", [R(A,1800), R(B,1900)], {"profit":50}, lost_on_price=True),
 C(23, "Key account, five containers and lost on price together", [R(A,1800), R(B,1900)], {"profit":40}, qty=5, key_account=True, lost_on_price=True),
 C(24, "Stays under the competitor price that beat us", [R(A,1800), R(B,1900)], {"profit":35}, competitor=2040),
 C(25, "Meets the customer's target", [R(A,1800), R(B,1900)], {"profit":20}, target=2020),
 C(26, "Target below the buy rate is not a cap", [R(A,1800), R(B,1900)], {"profit":60}, target=1900),
 C(27, "B/L fee is per shipment: one container", [R(A,1800,bl=300), R(B,1850)], {"carrier":B,"all_in_shipment":2050.0,"profit":None}),
 C(28, "B/L fee is per shipment: ten containers change the lowest", [R(A,1800,bl=300), R(B,1850)], {"carrier":A,"all_in_shipment":20300.0,"profit":30}, qty=10),
 C(29, "Same all-in: the lower ocean rate first", [R(A,1800,thc=200), R(B,1750,thc=250)], {"carrier":B,"profit":None}),
 C(30, "Profit goes on ocean freight only", [R(A,1800,sur=100,thc=200,bl=50), R(B,1950,thc=250)], {"carrier":A,"all_in_shipment":2150.0,"buy_ocean":1800.0,"profit":60,"sell_ocean":1860.0}),
 C(31, "Same carrier, special and standard rows: the standard one", [R(A,1500,ct="Named customer"), R(A,1800), R(B,1900)], {"carrier":A,"buy_ocean":1800.0}),
 C(32, "Valid on its last day", [R(A,1800,vt=D), R(B,1900)], {"carrier":A}),
]
json.dump(cases, open(os.path.join(HERE, "golden_cases.json"), "w", encoding="utf-8"), indent=1)

# ---- invented quotes, snapshots, bookings and invoices ----
random.seed(7)
CARS = [A, B, X, "Nile Star", "Sahara Feeder"]
LANES = [("Sokhna","Jeddah"),("Sokhna","Jebel Ali"),("Damietta","Piraeus"),("Alexandria","Mersin"),("Port Said East","Rotterdam")]
Q, S, BK, IV = [], [], [], []
for i in range(1, 41):
    ref = "Q-D%03d" % i; pol, pod = random.choice(LANES); qty = random.choice([1,1,2,2,5]); date = "2026-%02d-%02d" % (random.randint(6,11), random.randint(3,24))
    rows = []
    for c in random.sample(CARS, 3):
        o = random.randrange(1500, 2300, 25); sur = random.choice([0,0,0,100,150,250]); thc = random.choice([175,200,215,260])
        rows.append(dict(quote_ref=ref, carrier=c, pol=pol, pod=pod, terminal="", contract_type=random.choice(["","","","","Special"]),
                         valid_from=date[:8]+"01", valid_to=random.choice([date[:8]+"28", date[:8]+"28", ""]), ocean=o, surcharges=sur, thc=thc, bl=16, telex=15,
                         source="carrier offer email (dummy)"))
    S += rows
    style = random.random()
    okr = [r for r in rows if r["valid_to"] and not r["contract_type"]] or rows
    pick = min(okr, key=lambda r: r["ocean"]) if style < 0.45 else min(okr, key=lambda r: r["ocean"]+r["surcharges"]+r["thc"]) if style < 0.9 else random.choice(rows)
    oc, su, lo = qty*pick["ocean"], qty*pick["surcharges"], qty*pick["thc"]+pick["bl"]+pick["telex"]
    st = random.choice(["won","won","lost","lost","open"])
    Q.append(dict(quote_ref=ref, quote_date=date, customer="Dummy customer %d" % (i%7+1), pol=pol, pod=pod, eq="40HC", qty=qty, key_account="yes" if i%9==0 else "", urgent="yes" if i%11==0 else "",
                  quoted_carrier=pick["carrier"], quoted_ocean_total=oc, quoted_surcharges_total=su, quoted_local_total=lo, quoted_all_in=oc+su+lo,
                  sell_ocean_per_container=pick["ocean"]+50, status=st, lost_reason="price" if st=="lost" and i%2 else ""))
    if st == "won":
        bn = "DEMO-BK-%04d" % (5000+i); BK.append(dict(booking_no=bn, quote_ref=ref, carrier=pick["carrier"], etd=date))
        ex = random.random()
        IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="ocean", amount_usd=oc))
        IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="surcharge", amount_usd=su + (qty*120 if ex < 0.25 else 0)))
        IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="thc", amount_usd=qty*pick["thc"] + (qty*20 if 0.25 <= ex < 0.4 else 0)))
        IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="bl", amount_usd=pick["bl"]))
        IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="telex", amount_usd=pick["telex"]))
        if 0.4 <= ex < 0.55: IV.append(dict(booking_no=bn, invoice_no="DINV-%04d" % i, charge_type="detention", amount_usd=qty*90))
def w(name, rows):
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    with open(os.path.join(HERE, "..", "templates", name), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(list(rows[0].keys()))
w("quotes.csv", Q); w("rate_snapshots.csv", S); w("bookings.csv", BK); w("invoice_lines.csv", IV)
with open(os.path.join(HERE, "..", "templates", "blind_review.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow(["case_no","quote_ref","reviewer","reviewer_pick_carrier","reviewer_profit","tool_pick_carrier (filled after the review)","tool_profit (filled after)","agree (yes/no)","reviewer comment"])
print(len(cases), "golden cases ·", len(Q), "quotes ·", len(S), "rate rows ·", len(BK), "bookings ·", len(IV), "invoice lines")
