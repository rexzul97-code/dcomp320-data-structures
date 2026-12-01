"""Generate the terminal screenshots for the report from REAL runs of the program.

Each scenario runs `python main.py` (or the unittest suite) inside a pseudo-terminal, types the inputs, records
exactly what the program prints, and renders that transcript as a terminal-window PNG with headless Chrome.
Nothing is typed into the picture by hand: the text is the program's own output.
"""
from __future__ import annotations
import html, os, pty, re, select, subprocess, sys, time, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "screenshots")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def run_pty(cmd, inputs, wait=0.6):
    pid, fd = pty.fork()
    if pid == 0:
        os.chdir(ROOT)
        env = dict(os.environ, NO_COLOR="1", PYTHONUNBUFFERED="1", TERM="dumb", COLUMNS="110")
        os.execvpe(cmd[0], cmd, env)
    buf = b""

    def drain(t):
        nonlocal buf
        end = time.time() + t
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.05)
            if r:
                try:
                    d = os.read(fd, 65536)
                except OSError:
                    return False
                if not d:
                    return False
                buf += d
        return True

    drain(1.0)
    for line in inputs:
        os.write(fd, (line + "\n").encode())
        if not drain(wait):
            break
    drain(1.0)
    try:
        os.close(fd)
    except OSError:
        pass
    os.waitpid(pid, 0)
    text = ANSI.sub("", buf.decode("utf-8", "replace")).replace("\r\n", "\n").replace("\r", "")
    return text.split("\n")


def between(lines, start, end=None, offset=0):
    s = next(i for i, l in enumerate(lines) if start in l) + offset
    e = next((i for i in range(s + 1, len(lines)) if end and end in lines[i]), len(lines)) if end else len(lines)
    return lines[s:e]


def render(lines, name, title, width=1100):
    esc = "\n".join(html.escape(l.rstrip()) for l in lines).rstrip()
    h = 64 + 19 * (len(lines) + 2)
    page = f"""<!doctype html><meta charset=utf-8><style>
body{{margin:0;background:#F5F2EB;font-family:Consolas,'DejaVu Sans Mono',monospace}}
.win{{margin:14px;border-radius:8px;overflow:hidden;box-shadow:0 2px 10px #0004;width:{width-28}px}}
.bar{{background:#0A2342;color:#fff;font:600 13px 'DejaVu Sans',sans-serif;padding:9px 14px;display:flex;gap:8px;align-items:center}}
.dot{{width:11px;height:11px;border-radius:50%;background:#9DB0CF;display:inline-block}}
pre{{margin:0;background:#0B0B0C;color:#EDEDED;padding:14px 18px;font-size:13.5px;line-height:19px;white-space:pre}}
</style><div class=win><div class=bar><span class=dot></span><span class=dot></span><span class=dot></span>&nbsp;{html.escape(title)}</div>
<pre>{esc}</pre></div>"""
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False)
    tmp.write(page); tmp.close()
    path = os.path.join(OUT, name)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={width},{h}", f"--screenshot={path}", "file://" + tmp.name],
                   check=True, capture_output=True)
    os.unlink(tmp.name)
    print("wrote", name, len(lines), "lines")


def idx(lines, text, start=0):
    return next(i for i in range(start, len(lines)) if text in lines[i])


def main():
    T = "Terminal  -  python main.py"
    PY = sys.executable
    render(run_pty([PY, "main.py"], ["6"]), "01_main_menu.png", T)

    h = run_pty([PY, "main.py"], ["1", "3", "n", "n", "", "6"])
    render(h[idx(h, "Choose an option"):idx(h, "Source peg")], "03_hanoi_input.png", T)
    render(h[idx(h, "Moves:"):idx(h, "Press Enter to return")], "04_hanoi_output.png", T)

    t = run_pty([PY, "main.py"], ["2", "n", "", "6"])
    for head, name in (("Pre-order traversal", "07_preorder.png"), ("In-order traversal", "08_inorder.png"),
                       ("Post-order traversal", "09_postorder.png"), ("Level-order traversal", "10_levelorder.png")):
        a = idx(t, head)
        render(t[idx(t, "PROBLEM 2") - 1:idx(t, "Nodes:") + 1] + [""] + t[a:a + 5], name, T)

    hf = run_pty([PY, "main.py"], ["3", "", "n", "", "6"])
    render(hf[idx(hf, "Final Huffman codes"):idx(hf, "A) Length")], "12_huffman_codes.png", T)
    render(hf[idx(hf, "A) Length"):idx(hf, "Save the Huffman")], "13_huffman_encoding.png", T)

    g1 = run_pty([PY, "main.py"], ["4", "n", "", "6"])
    render(g1[idx(g1, "Shortest distance and path"):idx(g1, "PRIM - MINIMUM") - 1], "15_fig1_dijkstra.png", T)
    render(g1[idx(g1, "Required result"):idx(g1, "PRIM - MINIMUM") - 1], "16_fig1_shortest_path.png", T)
    render(g1[idx(g1, "PRIM - MINIMUM") - 1:idx(g1, "Save diagrams")], "17_fig1_prim_mst.png", T)

    g2 = run_pty([PY, "main.py"], ["5", "n", "", "6"])
    render(g2[idx(g2, "Shortest distance and path"):idx(g2, "PRIM - MINIMUM") - 1], "19_fig2_dijkstra.png", T)
    render(g2[idx(g2, "PRIM - MINIMUM") - 1:idx(g2, "Save diagrams")], "20_fig2_prim_mst.png", T)

    r = subprocess.run([PY, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT,
                       capture_output=True, text=True)
    u = [l for l in (r.stderr + r.stdout).split("\n") if l.strip()]
    render(["$ python -m unittest discover -s tests -t . -v"] + u[:6] + ["   ... (%d tests in total) ..." % (len(u) - 4)]
           + u[-4:], "21_test_results.png", "Terminal  -  unittest")


if __name__ == "__main__":
    main()
