"""Copy the Python algorithms into site/py so the Studio runs exactly the same code.

Run this after editing anything in algorithms/ or reporting.py:  python build_site.py
"""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(ROOT, "site", "py")
os.makedirs(os.path.join(DEST, "algorithms"), exist_ok=True)
shutil.copy(os.path.join(ROOT, "reporting.py"), DEST)
for name in os.listdir(os.path.join(ROOT, "algorithms")):
    if name.endswith(".py"):
        shutil.copy(os.path.join(ROOT, "algorithms", name), os.path.join(DEST, "algorithms"))
print("site/py is up to date.")
