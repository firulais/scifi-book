#!/usr/bin/env python3
"""Band 5 The Licence bauen: Web + PDFs, wie Band 1-3.

Roman PanO (roman5.html) + ALEPH (roman5-aleph.html), je 280 Abschnitte,
missionen5.html (Ziele abhakbar, Classified verdeckt), charaktere5.html,
PDFs The-Licence-Band5-PanO/ALEPH + The-Licence-Missionsbuch-Band5,
Index-Navigation. Gelesen-Marker/Zustandsblatt je Track ueber assets/app.js.
Aufruf: band1/tools/.venv/bin/python band5/baue_band5.py
Logik/Konfiguration: tools/baue_band45.py. Keine Uploads.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from baue_band45 import baue

if __name__ == "__main__":
    baue(5)
