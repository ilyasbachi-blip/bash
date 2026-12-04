#!/usr/bin/env python3
"""Injecte les données (data.py) dans template.html → dist/je-refais-ou-pas.html."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
data = subprocess.run([sys.executable, "-I", str(HERE / "data.py")], capture_output=True, text=True, check=True).stdout
json.loads(data.replace("\\u003c", "<"))  # vérifie que c'est du JSON
out = HERE.parent / "dist" / "je-refais-ou-pas.html"
out.write_text((HERE / "template.html").read_text(encoding="utf-8").replace("__DATA__", data), encoding="utf-8")
print(out, len(out.read_text(encoding="utf-8")), "caractères")
