# load_with_quarantine.py: Load every order file; send bad rows to a quarantine file instead of crashing.
import csv, logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("orders")

good, bad = [], []
for path in sorted(Path("data/orders").glob("*.csv")):
    with path.open(newline="") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                row["order_id"] = int(row["order_id"])
                row["quantity"] = int(row["quantity"])
                good.append(row)
            except ValueError as e:
                log.warning("bad row %s:%d (%s)", path.name, line_no, e)
                bad.append({**row, "file": path.name, "error": str(e)})

Path("out").mkdir(exist_ok=True)
with open("out/quarantine.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(bad[0].keys()) if bad else ["error"])
    w.writeheader(); w.writerows(bad)
log.info("loaded %d rows, quarantined %d", len(good), len(bad))
