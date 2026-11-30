import nbformat as nbf
nb = nbf.v4.new_notebook()
M = lambda s: nbf.v4.new_markdown_cell(s)
C = lambda s: nbf.v4.new_code_cell(s)
nb.cells = [
M("""# DCOMP320 Final Project - Data Structures and Algorithm
Limkokwing University of Creative Technology, Sierra Leone · Department of ICT

**Group:** Joshua Osangie Kamara (905004108) · Abraham Bobson Turay (905004736) · Isatu Bah (905004741) · Nusaibatu Kabba (905004364) · Princess Kpundeh (905003651)

**How to run (Google Colab, no install needed):**
1. Open this notebook in Colab (File > Upload notebook at colab.research.google.com).
2. Run the next cell and, when asked, upload `DCOMP320_Data_Structures_Project.zip`.
3. Run each cell below in order (Runtime > Run all works too)."""),
C('''# Step 1: get the project files into this notebook's workspace
import os, sys, zipfile, glob

if not os.path.isdir("algorithms") and os.path.isdir("../algorithms"):
    os.chdir("..")   # notebook kept in the colab/ subfolder
if not os.path.isdir("algorithms"):
    try:
        from google.colab import files
        print("Choose DCOMP320_Data_Structures_Project.zip ...")
        uploaded = files.upload()
        for name in uploaded:
            if name.lower().endswith(".zip"):
                with zipfile.ZipFile(name) as z:
                    z.extractall(".")
    except ImportError:
        pass
    found = glob.glob("**/algorithms", recursive=True)
    if not found:
        raise SystemExit("Could not find the project. Upload the zip and run this cell again.")
    os.chdir(os.path.dirname(found[0]) or ".")
sys.path.insert(0, os.getcwd())
print("Project folder:", os.getcwd())
print("Python", sys.version.split()[0])'''),
C('''# Step 2: helper to show the generated diagrams under each result
from IPython.display import Image, display
import reporting

def show(diagrams):
    for title, path in diagrams:
        print(title)
        display(Image(filename=path))'''),
M("## Problem 1: Tower of Hanoi (recursion)\nChange `N` to try other disk counts (1 to 16)."),
C('''N = 3
print(reporting.hanoi_report(N))
show(reporting.hanoi_diagrams(N))'''),
M("## Problem 2: Binary tree traversals (31 nodes)"),
C('''print(reporting.tree_report())
show(reporting.tree_diagrams())'''),
M("## Problem 3: Huffman coding (a=2, b=4, c=8, d=16, e=16)\nChange `SAMPLE` to encode a different string using only the letters a to e."),
C('''SAMPLE = "abcde"
print(reporting.huffman_report(SAMPLE))
show(reporting.huffman_diagrams())'''),
M("## Problem 4: Dijkstra and Prim\n### Figure 1 (includes the lowest-cost path from A to L)"),
C('''print(reporting.graph_report(1))
show(reporting.graph_diagrams(1))'''),
M("### Figure 2"),
C('''print(reporting.graph_report(2))
show(reporting.graph_diagrams(2))'''),
M("## Run the automated tests"),
C('''import subprocess
r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                   capture_output=True, text=True)
print(r.stdout + r.stderr)'''),
]
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nbf.write(nb, "colab/DCOMP320_Project.ipynb")
