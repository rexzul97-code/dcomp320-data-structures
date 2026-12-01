"use strict";
/* DCOMP320 Studio: the algorithms run as real Python (Pyodide) inside this page. */
const $ = (s, r = document) => r.querySelector(s);
const C = {navy: "#0a2342", navy2: "#2c4a7c", soft: "#9db0cf", pale: "#dce4f0", black: "#0b0b0c", off: "#f5f2eb", line: "#d8d3c8", grey: "#6b7280"};
const TEAM = [["Joshua Osangie Kamara", "905004108"], ["Abraham Bobson Turay", "905004736"], ["Isatu Bah", "905004741"],
              ["Nusaibatu Kabba", "905004364"], ["Princess Kpundeh", "905003651"]];
const PY_FILES = ["bridge.py", "reporting.py", "algorithms/__init__.py", "algorithms/stack.py", "algorithms/tower_of_hanoi.py",
                  "algorithms/binary_tree.py", "algorithms/huffman_coding.py", "algorithms/graph_algorithms.py", "algorithms/graph_data.py"];
const GALLERY = {
  tree: [["Binary tree", "03_binary_tree"], ["Pre-order", "04_preorder"], ["In-order", "05_inorder"], ["Post-order", "06_postorder"], ["Level-order", "07_levelorder"]],
  huffman: [["Huffman tree", "08_huffman_tree"]],
  graph1: [["Figure 1 graph", "09_figure1_graph"], ["Shortest path A to L", "10_figure1_shortest_path_A_to_L"], ["Shortest paths from A", "10b_figure1_shortest_path_tree"], ["Minimum spanning tree", "11_figure1_mst"]],
  graph2: [["Figure 2 graph", "12_figure2_graph"], ["Shortest paths from A", "13_figure2_shortest_paths"], ["Minimum spanning tree", "13b_figure2_mst"]],
};
const META = {
  hanoi: ["Problem 1", "Tower of Hanoi", "Recursive solution with numbered moves, the 2^n - 1 check and an animated puzzle."],
  tree: ["Problem 2", "Binary Tree Traversals", "Pre-order, in-order, post-order and level-order on the 31-node tree from the assignment."],
  huffman: ["Problem 3", "Huffman Coding", "Symbols a to e with frequencies 2, 4, 8, 16, 16: tree, codes and encoded length."],
  graph1: ["Problem 4", "Graph Algorithms - Figure 1", "Dijkstra (including the lowest-cost path A to L) and Prim's minimum spanning tree."],
  graph2: ["Problem 4", "Graph Algorithms - Figure 2", "Dijkstra from any vertex and Prim's minimum spanning tree."],
};
let bridge = null, current = "home", timer = null;

/* ---------------------------------------------------------------- engine */
function progress(pct, msg) { $("#bar").style.width = pct + "%"; if (msg) $("#boot-msg").textContent = msg; }
async function boot() {
  try {
    progress(15, "Loading Python...");
    const py = await loadPyodide({indexURL: "pyodide/"});
    progress(60, "Loading project code...");
    py.FS.mkdirTree("/home/pyodide/algorithms");
    for (const f of PY_FILES) {
      const r = await fetch("py/" + f);
      if (!r.ok) throw new Error("Missing file py/" + f);
      py.FS.writeFile("/home/pyodide/" + f, await r.text());
    }
    py.runPython("import sys\nsys.path.insert(0, '/home/pyodide')\nimport bridge");
    bridge = py.pyimport("bridge");
    progress(100, "Ready");
    $("#boot").classList.add("done");
    const h = location.hash.slice(1);
    show(h === "home" || META[h] ? h : "home");
  } catch (e) {
    progress(100, "Could not start the Python engine: " + e.message + ". Serve this folder over http (see README) instead of opening the file directly.");
  }
}
function call(fn, ...args) { return JSON.parse(bridge[fn](...args)); }

/* ------------------------------------------------------------- utilities */
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
const head = (v) => `<header class="top"><p class="eyebrow">${META[v][0]}</p><h1>${META[v][1]}</h1><p class="sub">${META[v][2]}</p></header>`;
function stopTimer() { if (timer) { clearInterval(timer); timer = null; } }
function resultsCard(text, steps, gallery) {
  const tabs = [["out", "Python output"]].concat(steps ? [["steps", "Step by step"]] : []).concat(gallery ? [["img", "Diagrams"]] : []);
  const imgs = (gallery || []).map(([t, f]) => `<figure class="shot" style="margin:0"><h3>${esc(t)}</h3><img src="diagrams/${f}.png" alt="${esc(t)}"></figure>`).join("");
  return `<section class="card" id="results"><div class="tabs">${tabs.map(([k, l], i) => `<button class="tab${i ? "" : " active"}" data-tab="${k}">${l}</button>`).join("")}</div>
    <pre class="output" data-pane="out">${esc(text.replace(/^\n/, ""))}</pre>
    ${steps ? `<pre class="output hidden" data-pane="steps">${esc(steps)}</pre>` : ""}
    ${gallery ? `<div class="gallery hidden" data-pane="img">${imgs}</div>` : ""}</section>`;
}
function wireTabs() {
  document.querySelectorAll(".tab").forEach((t) => t.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((x) => x.classList.toggle("active", x === t));
    document.querySelectorAll("[data-pane]").forEach((p) => p.classList.toggle("hidden", p.dataset.pane !== t.dataset.tab));
  }));
}
function setView(html) { $("#view").innerHTML = html; }
function show(view) {
  stopTimer(); current = view;
  document.querySelectorAll("nav button").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
  ({home, hanoi, tree, huffman, graph1: () => graph(1), graph2: () => graph(2)})[view]();
  window.scrollTo(0, 0); history.replaceState(null, "", "#" + view);
}

/* ------------------------------------------------------------------ home */
function home() {
  const h = call("hanoi_run", "3"), t = call("tree_run"), hf = call("huffman_run", "abcde");
  const d = call("dijkstra_run", "1", "A", "L"), p1 = call("prim_run", "1", "A"), p2 = call("prim_run", "2", "A");
  const tiles = [["hanoi", "1", "Tower of Hanoi", h.hanoi.moves.length + " moves", "for 3 disks (2^3 - 1)"],
    ["tree", "2", "Binary Tree", t.nodes + " nodes", "four traversals"],
    ["huffman", "3", "Huffman Coding", hf.weighted + " bits", "vs " + hf.fixed + " fixed-length"],
    ["graph1", "4", "Graph - Figure 1", "A to L = " + d.cost, "MST weight " + p1.total],
    ["graph2", "5", "Graph - Figure 2", "MST " + p2.total, "Prim from A"]];
  setView(`<section class="hero"><div><span class="pill"><b></b> Running real Python in your browser</span>
      <h1>DCOMP320 Studio</h1><p>Four data-structure and algorithm problems, solved in Python and explained visually. Pick a problem to see the animation, the step-by-step working and the final results.</p>
      <button class="cta" data-go="hanoi">Start with Tower of Hanoi</button></div><img src="assets/logo_wide.png" alt="Limkokwing University of Creative Technology logo"></section>
    <div class="tiles">${tiles.map(([v, n, t2, big, lbl]) => `<button class="tile" data-go="${v}"><small>PROBLEM ${n}</small><h3>${t2}</h3><div class="big">${big}</div><div class="lbl">${lbl}</div></button>`).join("")}</div>
    <section class="card"><div class="card-head"><h2>Group members</h2></div><div class="team">${TEAM.map(([n, i]) => `<div>${esc(n)}<span>${i}</span></div>`).join("")}</div></section>`);
  document.querySelectorAll("[data-go]").forEach((b) => b.addEventListener("click", () => show(b.dataset.go)));
}

/* ---------------------------------------------------------------- hanoi */
function hanoi() {
  setView(head("hanoi") + `<section class="card controls"><label>Number of disks (1-16)<input id="n" value="3" inputmode="numeric" autocomplete="off"></label><button id="run">Solve</button><p class="hint">The animation is available for up to 8 disks.</p></section>
    <div id="msg" class="message hidden" role="alert"></div><div id="hbody"></div>`);
  const run = () => {
    stopTimer();
    const r = call("hanoi_run", $("#n").value);
    const msg = $("#msg"); msg.classList.toggle("hidden", r.ok); if (!r.ok) { msg.textContent = r.error; return; }
    const g = r.hanoi.n === 3 ? [["Initial and final arrangement (3 disks)", "hanoi_n3_initial_final"], ["All 7 moves", "hanoi_n3_all_moves"]] : null;
    $("#hbody").innerHTML = (r.hanoi.n <= 8 ? `<section class="card"><div class="card-head"><h2>Interactive animation</h2><span id="pstat" class="pill"></span></div>
      <canvas id="cv" width="900" height="300" style="width:100%;height:auto;background:#f5f2eb;border-radius:12px;border:1px solid #d8d3c8"></canvas>
      <div class="seg" style="margin:12px 0 0"><button id="p0">&#9198; Start</button><button id="pPrev">&#9664; Prev</button><button id="pp" class="on">&#9654; Play</button><button id="pNext">Next &#9654;</button><button id="p9">End &#9197;</button>
      <label class="grow">Speed <input type="range" id="sp" min="1" max="10" value="5"></label></div></section>` : "") + resultsCard(r.text, null, g);
    wireTabs(); if (r.hanoi.n <= 8) player(r.hanoi);
  };
  $("#run").addEventListener("click", run); $("#n").addEventListener("keydown", (e) => { if (e.key === "Enter") run(); });
  run();
}
function rrect(ctx, x, y, w, h, r) {   // works in every browser (ctx.roundRect is missing in older ones)
  ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function mix(a, b, t) { const p = (h, i) => parseInt(h.slice(i, i + 2), 16); return "#" + [1, 3, 5].map((i) => Math.round(p(a, i) + (p(b, i) - p(a, i)) * t).toString(16).padStart(2, "0")).join(""); }
function player(data) {
  let step = 0; const total = data.moves.length;
  const draw = () => {
    const cv = $("#cv"), ctx = cv.getContext("2d"), W = cv.width, H = cv.height, n = data.n, seg = W / 3, base = H - 48, dh = Math.min(28, (H - 110) / n);
    ctx.clearRect(0, 0, W, H); ctx.fillStyle = C.black; ctx.fillRect(20, base, W - 40, 10);
    const moved = step ? data.moves[step - 1][0] : null;
    data.states[step].forEach((peg, i) => {
      const cx = seg * i + seg / 2;
      ctx.fillStyle = C.black; ctx.fillRect(cx - 4, base - n * dh - 22, 8, n * dh + 22);
      ctx.fillStyle = C.navy; ctx.font = "600 14px Segoe UI, sans-serif"; ctx.textAlign = "center"; ctx.fillText(["A  Source", "B  Auxiliary", "C  Destination"][i], cx, base + 32);
      peg.forEach((d, lvl) => {
        const w = (seg - 40) * (0.28 + 0.72 * d / n), y = base - (lvl + 1) * dh;
        ctx.fillStyle = mix(C.soft, C.navy, n === 1 ? 1 : (d - 1) / (n - 1)); ctx.strokeStyle = d === moved ? C.black : C.navy; ctx.lineWidth = d === moved ? 3 : 1;
        ctx.beginPath(); rrect(ctx, cx - w / 2, y + 2, w, dh - 4, 7); ctx.fill(); ctx.stroke();
        ctx.fillStyle = d > n / 2 ? "#fff" : C.black; ctx.font = "700 12px sans-serif"; ctx.fillText(String(d), cx, y + dh / 2 + 5);
      });
    });
    const m = step ? data.moves[step - 1] : null;
    $("#pstat").textContent = m ? `Move ${step} of ${total}: disk ${m[0]} from ${m[1]} to ${m[2]}` : `Start - ${total} moves to go`;
  };
  const go = (s) => { step = Math.max(0, Math.min(total, s)); draw(); };
  const stop = () => { stopTimer(); $("#pp").innerHTML = "&#9654; Play"; };
  $("#p0").onclick = () => { stop(); go(0); }; $("#pPrev").onclick = () => { stop(); go(step - 1); };
  $("#pNext").onclick = () => { stop(); go(step + 1); }; $("#p9").onclick = () => { stop(); go(total); };
  const start = () => { stopTimer(); timer = setInterval(() => { if (step >= total) stop(); else go(step + 1); }, 1100 - Number($("#sp").value) * 100); };
  $("#pp").onclick = () => { if (timer) { stop(); return; } if (step >= total) go(0); $("#pp").innerHTML = "&#10074;&#10074; Pause"; start(); };
  $("#sp").oninput = () => { if (timer) start(); };
  draw();
  $("#pp").click();                       // start playing straight away; press Pause to stop
}

/* ----------------------------------------------------------------- tree */
function tree() {
  const r = call("tree_run"); let which = "Pre-order", idx = 0;
  const pos = (v) => { const lvl = Math.floor(Math.log2(v)), i = v - 2 ** lvl; return [(i + 0.5) * 1000 / 2 ** lvl, 34 + lvl * 72]; };
  setView(head("tree") + `<section class="card"><div class="seg" id="tseg">${Object.keys(r.orders).map((k) => `<button data-o="${k}" class="${k === which ? "on" : ""}">${k}</button>`).join("")}
      <button id="tplay" class="on" style="margin-left:14px">&#9654; Play</button><button id="tshow">Show all</button><span class="grow" id="trule"></span></div>
      <svg class="viz" viewBox="0 0 1000 370" id="tsvg" role="img" aria-label="Binary tree with 31 nodes"></svg><div class="chips" id="tchips"></div></section>` + resultsCard(r.text, null, GALLERY.tree));
  const rules = {"Pre-order": "Root, Left, Right", "In-order": "Left, Root, Right", "Post-order": "Left, Right, Root", "Level-order": "Level by level (queue)"};
  const draw = () => {
    const order = r.orders[which], seen = new Set(order.slice(0, idx)), now = idx ? order[idx - 1] : null;
    let s = r.edges.map(([a, b]) => { const [x1, y1] = pos(a), [x2, y2] = pos(b); return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${seen.has(a) && seen.has(b) ? C.navy : C.line}" stroke-width="${seen.has(a) && seen.has(b) ? 3 : 2}"/>`; }).join("");
    for (let v = 1; v <= r.nodes; v++) {
      const [x, y] = pos(v), on = seen.has(v), cur = v === now;
      s += `<circle cx="${x}" cy="${y}" r="16" fill="${cur ? C.black : on ? C.navy : "#fff"}" stroke="${cur ? C.black : C.navy}" stroke-width="2"/><text x="${x}" y="${y + 4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="${on || cur ? "#fff" : C.navy}">${v}</text>`;
    }
    $("#tsvg").innerHTML = s; $("#trule").textContent = rules[which];
    $("#tchips").innerHTML = order.map((v, i) => `<span class="${i < idx ? "on" : ""}${i === idx - 1 ? " now" : ""}">${v}</span>`).join("");
  };
  const stop = () => { stopTimer(); $("#tplay").innerHTML = "&#9654; Play"; };
  document.querySelectorAll("#tseg [data-o]").forEach((b) => b.onclick = () => { stop(); which = b.dataset.o; idx = r.orders[which].length;
    document.querySelectorAll("#tseg [data-o]").forEach((x) => x.classList.toggle("on", x === b)); draw(); });
  $("#tshow").onclick = () => { stop(); idx = r.orders[which].length; draw(); };
  $("#tplay").onclick = () => { if (timer) { stop(); return; } idx = 0; draw(); $("#tplay").innerHTML = "&#10074;&#10074; Pause";
    timer = setInterval(() => { if (idx >= r.orders[which].length) stop(); else { idx++; draw(); } }, 420); };
  idx = r.orders[which].length; draw(); wireTabs();
  $("#tplay").click();                    // animate the first traversal automatically
}

/* -------------------------------------------------------------- huffman */
function huffman() {
  setView(head("huffman") + `<section class="card controls"><label>Sample string (a-e only)<input id="txt" value="abcde" autocomplete="off"></label><button id="run">Encode</button><p class="hint">Frequencies are fixed by the assignment: a=2, b=4, c=8, d=16, e=16.</p></section>
    <div id="msg" class="message hidden" role="alert"></div><div id="hbody"></div>`);
  const run = () => {
    const r = call("huffman_run", $("#txt").value), msg = $("#msg"); msg.classList.toggle("hidden", r.ok);
    if (!r.ok) { msg.textContent = r.error; return; }
    const leaves = []; const place = (n, d) => { if (!n.left) { n.x = leaves.length; leaves.push(n); } else { place(n.left, d + 1); place(n.right, d + 1); n.x = (n.left.x + n.right.x) / 2; } n.d = d; };
    place(r.tree, 0); const X = (n) => 90 + n.x * 150, Y = (n) => 40 + n.d * 80; let svg = "";
    const edges = (n) => { if (!n.left) return; [[n.left, "0"], [n.right, "1"]].forEach(([c, b]) => {
      svg += `<line x1="${X(n)}" y1="${Y(n)}" x2="${X(c)}" y2="${Y(c)}" stroke="${C.navy2}" stroke-width="2.5"/><text x="${(X(n) + X(c)) / 2 + (b === "0" ? -12 : 12)}" y="${(Y(n) + Y(c)) / 2}" font-size="14" font-weight="700" fill="${C.navy}" text-anchor="middle">${b}</text>`; edges(c); }); };
    edges(r.tree);
    const nodes = (n) => { const leaf = !n.left;
      svg += leaf ? `<rect x="${X(n) - 32}" y="${Y(n) - 18}" width="64" height="36" rx="10" fill="${C.black}"/><text x="${X(n)}" y="${Y(n) + 5}" text-anchor="middle" fill="#fff" font-weight="700" font-size="15">${n.symbol} (${n.freq})</text><text x="${X(n)}" y="${Y(n) + 38}" text-anchor="middle" fill="${C.navy}" font-weight="700" font-family="Consolas,monospace" font-size="14">${r.codes[n.symbol]}</text>`
        : `<circle cx="${X(n)}" cy="${Y(n)}" r="22" fill="${C.navy}"/><text x="${X(n)}" y="${Y(n) + 5}" text-anchor="middle" fill="#fff" font-weight="700" font-size="14">${n.freq}</text>`;
      if (n.left) { nodes(n.left); nodes(n.right); } };
    nodes(r.tree);
    const rows = Object.keys(r.codes).sort().map((s) => `<tr><td>${s}</td><td>${r.freq[s]}</td><td>${r.codes[s]}</td><td>${r.codes[s].length}</td></tr>`).join("");
    $("#hbody").innerHTML = `<div class="two"><section class="card"><div class="card-head"><h2>Huffman tree</h2></div><svg class="viz" viewBox="0 0 ${leaves.length * 150 + 30} 400" role="img" aria-label="Huffman tree">${svg}</svg></section>
      <section class="card"><div class="card-head"><h2>Codes</h2></div><table class="code-table"><tr><th>Symbol</th><th>Freq</th><th>Code</th><th>Bits</th></tr>${rows}</table>
      <div class="stats"><div class="stat"><b>${r.fixed}</b><span>fixed 3-bit total</span></div><div class="stat alt"><b>${r.weighted}</b><span>Huffman weighted</span></div><div class="stat"><b>${r.saved}</b><span>bits saved</span></div></div>
      <div class="bits" title="Encoded sample">${esc(r.sample)} &rarr; ${r.encoded} (${r.encoded.length} bits)</div></section></div>` + resultsCard(r.text, r.steps.join("\n\n"), GALLERY.huffman);
    wireTabs();
  };
  $("#run").addEventListener("click", run); $("#txt").addEventListener("keydown", (e) => { if (e.key === "Enter") run(); });
  run();
}

/* --------------------------------------------------------------- graphs */
function graph(fig) {
  const view = "graph" + fig, g = call("graph_run", String(fig));
  const opts = (sel) => g.vertices.map((v) => `<option${v === sel ? " selected" : ""}>${v}</option>`).join("");
  setView(head(view) + `<section class="card controls"><label>Algorithm<select id="alg"><option value="dijkstra">Dijkstra (shortest paths)</option><option value="prim">Prim (minimum spanning tree)</option></select></label>
      <label>Start vertex<select id="src">${opts("A")}</select></label><label id="tl">Target vertex<select id="tgt">${opts(fig === 1 ? "L" : g.vertices[g.vertices.length - 1])}</select></label><button id="run">Run</button></section>
    <div class="two"><section class="card"><div class="card-head"><h2>Graph explorer</h2><span id="gstat" class="pill"></span></div><svg class="viz" id="gsvg" viewBox="0 0 1000 620" role="img" aria-label="Weighted graph"></svg></section>
    <section class="card"><div class="card-head"><h2>Result</h2></div><div id="gres"></div></section></div><div id="rc"></div>`);
  const P = (v) => [g.pos[v][0] * 100 + 45, g.pos[v][1] * 82 + 40], key = (a, b) => [a, b].sort().join("");
  let steps = "";
  const draw = (hiPath, hiTree) => {
    const onPath = new Set(), onTree = new Set();
    (hiPath || []).forEach((v, i) => { if (i) onPath.add(key(hiPath[i - 1], v)); }); (hiTree || []).forEach(([a, b]) => onTree.add(key(a, b)));
    let s = "";
    g.edges.forEach(([a, b, w]) => { const [x1, y1] = P(a), [x2, y2] = P(b), k = key(a, b), hot = onPath.has(k), soft = onTree.has(k);
      s += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${hot ? C.black : soft ? C.navy : C.soft}" stroke-width="${hot ? 7 : soft ? 4.5 : 2}"/>`; });
    g.edges.forEach(([a, b, w]) => { const [x1, y1] = P(a), [x2, y2] = P(b), mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
      s += `<rect x="${mx - 14}" y="${my - 11}" width="28" height="22" rx="6" fill="${C.off}" stroke="${C.line}"/><text x="${mx}" y="${my + 5}" text-anchor="middle" font-size="13" font-weight="700" fill="${C.navy}">${w}</text>`; });
    g.vertices.forEach((v) => { const [x, y] = P(v), hot = (hiPath || []).includes(v);
      s += `<circle cx="${x}" cy="${y}" r="22" fill="${hot ? C.black : C.navy}" stroke="#fff" stroke-width="3"/><text x="${x}" y="${y + 6}" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">${v}</text>`; });
    $("#gsvg").innerHTML = s;
  };
  const run = () => {
    const alg = $("#alg").value, src = $("#src").value, tgt = $("#tgt").value; $("#tl").classList.toggle("hidden", alg !== "dijkstra");
    if (alg === "dijkstra") {
      const r = call("dijkstra_run", String(fig), src, tgt); if (!r.ok) { $("#gres").textContent = r.error; return; }
      draw(r.path, r.tree); steps = r.steps.join("\n\n");
      $("#gstat").textContent = r.path.length ? `Cost ${src} to ${tgt}: ${r.cost}` : `${tgt} is not reachable`;
      $("#gres").innerHTML = `<div class="stats"><div class="stat"><b>${r.cost === null ? "none" : r.cost}</b><span>lowest cost ${src} to ${tgt}</span></div></div><div class="bits">${r.path.length ? r.path.join(" &rarr; ") : "No path"}</div>
        <table class="code-table"><tr><th>Vertex</th><th>Distance</th></tr>${Object.entries(r.distances).map(([v, d]) => `<tr><td>${v}</td><td>${d === null ? "unreachable" : d}</td></tr>`).join("")}</table>`;
    } else {
      const r = call("prim_run", String(fig), src); if (!r.ok) { $("#gres").textContent = r.error; return; }
      draw([], r.edges); steps = r.steps.join("\n");
      $("#gstat").textContent = `MST weight ${r.total}`;
      $("#gres").innerHTML = `<div class="stats"><div class="stat"><b>${r.total}</b><span>total MST weight</span></div><div class="stat alt"><b>${r.edges.length}</b><span>edges chosen</span></div></div>
        <table class="code-table"><tr><th>Edge</th><th>Weight</th></tr>${r.edges.map(([a, b, w]) => `<tr><td>${a} - ${b}</td><td>${w}</td></tr>`).join("")}</table>`;
    }
    $("#rc").innerHTML = resultsCard(g.text, steps, GALLERY[view]); wireTabs();
  };
  $("#run").onclick = run; ["alg", "src", "tgt"].forEach((id) => $("#" + id).onchange = run);
  run();
}

document.querySelectorAll("nav button").forEach((b) => b.addEventListener("click", () => bridge && show(b.dataset.view)));
window.addEventListener("error", (e) => {
  const b = document.createElement("div"); b.className = "message"; b.style.cssText = "position:fixed;bottom:12px;right:12px;max-width:420px;z-index:60";
  b.textContent = "Something went wrong in the page: " + e.message + " (try a hard refresh with Ctrl+F5)"; document.body.appendChild(b);
});
boot();
