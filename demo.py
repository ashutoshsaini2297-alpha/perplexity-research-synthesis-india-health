"""Evidence register quality checker; it does not generate or verify research claims."""
import csv, sys
from pathlib import Path
REQUIRED={"claim","source_title","url","source_type","verification_status"}
def audit(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader=csv.DictReader(f)
        missing=REQUIRED-set(reader.fieldnames or [])
        if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
        rows=list(reader)
    issues=[]
    for i,row in enumerate(rows, start=2):
        for field in REQUIRED:
            if not (row.get(field) or "").strip(): issues.append(f"row {i}: blank {field}")
        if row.get("verification_status") not in {"verified_primary","verified_secondary","pending","rejected"}:
            issues.append(f"row {i}: invalid verification_status")
    return {"rows":len(rows),"issues":issues,"ready":bool(rows) and not issues}
if __name__ == "__main__":
    p=sys.argv[1] if len(sys.argv)>1 else "source_register.csv"
    print(audit(Path(__file__).parent/p))
