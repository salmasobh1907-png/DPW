"""Read the CSV files of a data folder. Columns are listed in proof/templates/."""
import csv, os

def read(folder, name):
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        raise SystemExit("Missing file: " + p)
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def pct(a, b):
    return "n/a" if not b else "%.0f%%" % (100.0 * a / b)
