#!/usr/bin/env python3
"""Print the pipeline state of every lead."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = []
for d in sorted((root / "leads").glob("*/")):
    if not (d / "lead.md").exists():
        continue
    lead = (d / "lead.md").read_text("utf-8", errors="replace")
    score = re.search(r"^- score:\s*(\d)", lead, re.M)
    design = (d / "design.md").read_text("utf-8") if (d / "design.md").exists() else ""
    email = (d / "email.md").read_text("utf-8") if (d / "email.md").exists() else ""
    st = re.search(r"^- status:\s*(.+)$", email, re.M)
    if re.search(r"^- skipped:", lead, re.M):
        stage = "skipped (see lead.md)"
    elif (d / "order.md").exists():
        stage = "ORDER"
    elif st:
        stage = "email: " + st.group(1).strip()
    elif re.search(r"^preview:\s*\S+", design, re.M):
        stage = "preview live, waiting for Ola"
    elif design:
        stage = "built, preview not online"
    elif (d / "site").exists():
        stage = "HALF-BUILT"
    else:
        stage = "waiting for Juno"
    rows.append((d.name, score.group(1) if score else "?", stage))
waiting = sum(1 for r in rows if r[2] == "waiting for Juno")
for name, score, stage in rows:
    print(f"{name:52} score {score}  {stage}")
print(f"\n{len(rows)} leads; {waiting} waiting for Juno; "
      f"{sum(1 for r in rows if r[2]=='HALF-BUILT')} half-built; "
      f"{sum(1 for r in rows if r[2].startswith('preview live'))} waiting for Ola")
