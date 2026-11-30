"""Quick self-check for the Studio's Python side (run from the project root:  python site/check_site.py)."""
import filecmp, importlib.util, json, os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, root)
bad = [f for f in os.listdir(os.path.join(root, "algorithms")) if f.endswith(".py")
       and not filecmp.cmp(os.path.join(root, "algorithms", f), os.path.join(root, "site", "py", "algorithms", f), shallow=False)]
if not filecmp.cmp(os.path.join(root, "reporting.py"), os.path.join(root, "site", "py", "reporting.py"), shallow=False):
    bad.append("reporting.py")
assert not bad, f"site/py is out of date for {bad}: run python build_site.py"
spec = importlib.util.spec_from_file_location("bridge", os.path.join(root, "site", "py", "bridge.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
j = lambda s: json.loads(s)
assert len(j(b.hanoi_run("3"))["hanoi"]["moves"]) == 7
assert j(b.hanoi_run("x"))["ok"] is False
assert j(b.tree_run())["orders"]["Level-order"] == list(range(1, 32))
h = j(b.huffman_run("abcde")); assert (h["weighted"], h["fixed"], h["saved"]) == (96, 138, 42)
assert j(b.huffman_run("xyz"))["ok"] is False
d = j(b.dijkstra_run("1", "A", "L")); assert d["path"] == list("ADHEJL") and d["cost"] == 20
assert j(b.prim_run("1", "A"))["total"] == 35 and j(b.prim_run("2", "A"))["total"] == 42
print("Studio Python checks passed.")
