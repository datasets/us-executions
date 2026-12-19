"""Build data/*.csv from DPIC's execution database in archive/ (victim detail columns are left out)."""
import csv, datetime, os
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
src = list(csv.DictReader(open(os.path.join(A, "dpic-executions.csv"), encoding="utf-8-sig")))
METHODS = ["Lethal Injection", "Electrocution", "Gas", "Firing Squad", "Hanging"]
rows = []
for r in src:
    d = datetime.datetime.strptime(r["Execution Date"], "%m/%d/%Y").date()
    name = " ".join(p for p in [r["First Name"], r["Middle Name(s)"], r["Last Name"], r["Suffix"]] if p.strip())
    assert r["Method"] in METHODS, r["Method"]
    sentence = datetime.datetime.strptime(r["Sentence Date"].split(",")[0].strip(), "%m/%d/%Y").date().isoformat() if r["Sentence Date"].strip() else ""
    rows.append([int(r["Sequence Number"]), d.isoformat(), d.year, name, r["Race"], r["Sex"], r["Age"], r["Jurisdiction"], r["State Abbreviation"],
                 r["Jurisdiction Type"], r["Sub Jurisdiction"], r["State of Incident"], r["County of Incident"], r["Region of Incident"], r["Method"], r["Protocol"],
                 sentence, r["Years from Sentence to Execution"], r["Number of Victims"], r["Victim Races Includes White"],
                 r["Foreign National"], r["Country"], r["Juvenile"], r["Volunteer"], r["Military Veteran"], r["Intellectual Disability"]])
rows.sort()
assert [r[0] for r in rows] == list(range(1, len(rows) + 1)), "sequence numbers should run 1..n"
with open(os.path.join(D, "executions.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["sequence", "date", "year", "name", "race", "sex", "age", "jurisdiction", "state_code", "jurisdiction_type", "sub_jurisdiction",
                "state_of_incident", "county_of_incident", "region_of_incident", "method", "protocol", "sentence_date", "years_sentence_to_execution",
                "victims", "any_white_victim", "foreign_national", "nationality", "juvenile_at_offence", "volunteer", "military_veteran", "intellectual_disability"])
    w.writerows(rows)

last = max(r[1] for r in rows)
by_year = Counter(r[2] for r in rows)
by_year_method = Counter((r[2], r[14]) for r in rows)
this_year = datetime.date.today().year
with open(os.path.join(D, "executions-by-year.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "executions"] + [m.lower().replace(" ", "_") for m in METHODS] + ["complete_year"])
    for y in range(1977, max(int(last[:4]), this_year) + 1):
        w.writerow([y, by_year[y]] + [by_year_method[(y, m)] for m in METHODS] + ["true" if y < this_year else "false"])
by_state = Counter(r[7] for r in rows)
with open(os.path.join(D, "executions-by-jurisdiction.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["jurisdiction", "executions", "first_year", "last_year"])
    for j, n in by_state.most_common():
        ys = [r[2] for r in rows if r[7] == j]
        w.writerow([j, n, min(ys), max(ys)])
print(len(rows), "executions to", last)
