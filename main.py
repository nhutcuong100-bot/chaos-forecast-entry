import os
from pathlib import Path

ENTRY = "May 2027: the petrol pump reprices while you fill — $8.60 a litre at the pump, $10.90 at the till, and the attendant bills you for the gap."

out = Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
