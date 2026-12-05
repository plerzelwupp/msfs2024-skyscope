"""Baut Skyscope als einzelnes Programm (ohne Python beim Nutzer).

Aufruf (im Projektordner):  pip install pyinstaller  &&  python tools/build_exe.py
Ergebnis:                   dist/Skyscope(.exe)
Auf GitHub erledigt das .github/workflows/release.yml bei jeder neuen Version.
"""
import os
from pathlib import Path

import PyInstaller.__main__

root = Path(__file__).resolve().parent.parent
os.chdir(root)
PyInstaller.__main__.run([
    "server.py",
    "--name", "Skyscope",
    "--onefile",
    "--console",          # Konsolenfenster zeigt, dass Skyscope laeuft; Schliessen beendet es
    "--noconfirm",
    "--clean",
    "--add-data", f"public{os.pathsep}public",
    "--add-data", f"data{os.pathsep}data",
])
