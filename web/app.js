"use strict";
const $ = (s) => document.querySelector(s);
const VIEWS = {
  hanoi:  {eyebrow: "Problem 1", title: "Tower of Hanoi", sub: "Recursive solution with numbered moves, a 2^n - 1 check and an animated puzzle."},
  tree:   {eyebrow: "Problem 2", title: "Binary Tree Traversals", sub: "Pre-order, in-order, post-order and level-order on the 31-node tree from the assignment."},
  huffman:{eyebrow: "Problem 3", title: "Huffman Coding", sub: "Symbols a, b, c, d, e with frequencies 2, 4, 8, 16, 16: tree, codes and encoded length."},
  graph1: {eyebrow: "Problem 4", title: "Graph Algorithms - Figure 1", sub: "Dijkstra from A (including the lowest-cost path A to L) and Prim's minimum spanning tree."},
  graph2: {eyebrow: "Problem 4", title: "Graph Algorithms - Figure 2", sub: "Dijkstra from A to every vertex and Prim's minimum spanning tree."},
};
let current = "hanoi", player = null;

function showMessage(text) { const m = $("#message"); m.textContent = text; m.classList.toggle("hidden", !text); }

function setControls(view) {
  const c = $("#controls");
  if (view === "hanoi") {
    c.innerHTML = '<label>Number of disks (1-16)<input id="n" type="text" inputmode="numeric" value="3" autocomplete="off"></label><button id="run">Solve</button><p class="hint">The animation player is available for up to 8 disks.</p>';
  } else if (view === "huffman") {
    c.innerHTML = '<label>Sample string (a-e only)<input id="text" type="text" value="abcde" autocomplete="off"></label><button id="run">Encode</button>';
  } else {
    c.innerHTML = '<button id="run">Run again</button><p class="hint">Results are computed by the same Python modules as the menu application.</p>';
  }
  $("#run").addEventListener("click", load);
  c.querySelectorAll("input").forEach((i) => i.addEventListener("keydown", (e) => { if (e.key === "Enter") load(); }));
}

function url(view) {
  if (view === "hanoi") return "/api/hanoi?n=" + encodeURIComponent($("#n").value);
  if (view === "tree") return "/api/tree";
  if (view === "huffman") return "/api/huffman?text=" + encodeURIComponent($("#text").value);
  return "/api/graph?fig=" + view.slice(-1);
}

async function load() {
  showMessage("");
  try {
    const res = await fetch(url(current));
    const data = await res.json();
    if (!res.ok) { showMessage(data.error || "Something went wrong."); return; }
    $("#output").textContent = data.text.replace(/^\n/, "");
    const g = $("#gallery"); g.innerHTML = "";
    for (const img of data.images) {
      const f = document.createElement("figure"); f.className = "shot"; f.style.margin = 0;
      f.innerHTML = "<h3></h3><img alt=''>";
      f.querySelector("h3").textContent = img.title;
      const el = f.querySelector("img"); el.src = img.url + "?t=" + Date.now(); el.alt = img.title;
      g.appendChild(f);
    }
    setupPlayer(data.hanoi);
  } catch (e) { showMessage("Could not reach the server: " + e.message); }
}

function selectView(view) {
  current = view;
  document.querySelectorAll("nav button").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
  const v = VIEWS[view];
  $("#eyebrow").textContent = v.eyebrow; $("#title").textContent = v.title; $("#sub").textContent = v.sub;
  $("#player").classList.add("hidden"); stopPlayer();
  setControls(view); selectTab("text"); load();
}

function selectTab(tab) {
  document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t.dataset.tab === tab));
  $("#output").classList.toggle("hidden", tab !== "text");
  $("#gallery").classList.toggle("hidden", tab !== "diagrams");
}

/* ---------- Tower of Hanoi player (canvas) ---------- */
const COL = {navy: "#0a2342", soft: "#9db0cf", black: "#0b0b0c", off: "#f5f2eb"};
function mix(a, b, t) { const p = (h, i) => parseInt(h.slice(i, i + 2), 16);
  return "#" + [1, 3, 5].map((i) => Math.round(p(a, i) + (p(b, i) - p(a, i)) * t).toString(16).padStart(2, "0")).join(""); }

function stopPlayer() { if (player && player.timer) { clearInterval(player.timer); player.timer = null; } const b = $("#p-play"); if (b) b.innerHTML = "&#9654; Play"; }

function setupPlayer(data) {
  stopPlayer();
  const box = $("#player");
  if (!data || data.n > 8) { box.classList.add("hidden"); player = null; return; }
  box.classList.remove("hidden");
  player = {data, step: 0, timer: null};
  draw();
}

function draw() {
  const {data, step} = player, n = data.n, state = data.states[step];
  const cv = $("#hanoi-canvas"), ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
  ctx.clearRect(0, 0, W, H);
  const seg = W / 3, base = H - 48, dh = Math.min(28, (H - 110) / n);
  ctx.fillStyle = COL.black; ctx.fillRect(20, base, W - 40, 10);
  const names = ["A  Source", "B  Auxiliary", "C  Destination"];
  const moved = step > 0 ? data.moves[step - 1][0] : null;
  state.forEach((peg, i) => {
    const cx = seg * i + seg / 2;
    ctx.fillStyle = COL.black; ctx.fillRect(cx - 4, base - n * dh - 22, 8, n * dh + 22);
    ctx.fillStyle = COL.navy; ctx.font = "600 14px Inter, Tahoma, sans-serif"; ctx.textAlign = "center";
    ctx.fillText(names[i], cx, base + 32);
    peg.forEach((d, lvl) => {
      const w = (seg - 40) * (0.28 + 0.72 * d / n), y = base - (lvl + 1) * dh;
      ctx.fillStyle = mix(COL.soft, COL.navy, n === 1 ? 1 : (d - 1) / (n - 1));
      ctx.strokeStyle = d === moved ? COL.black : COL.navy; ctx.lineWidth = d === moved ? 3 : 1;
      ctx.beginPath(); ctx.roundRect(cx - w / 2, y + 2, w, dh - 4, 7); ctx.fill(); ctx.stroke();
      ctx.fillStyle = d > n / 2 ? "#fff" : COL.black; ctx.font = "700 12px Inter, sans-serif";
      ctx.fillText(String(d), cx, y + dh / 2 + 5);
    });
  });
  const mv = step > 0 ? data.moves[step - 1] : null;
  $("#player-status").textContent = mv
    ? `Move ${step} of ${data.moves.length}: disk ${mv[0]} from ${mv[1]} to ${mv[2]}`
    : `Start - ${data.moves.length} moves to go`;
}

function go(step) { if (!player) return; player.step = Math.max(0, Math.min(player.data.moves.length, step)); draw(); }
function togglePlay() {
  if (!player) return;
  if (player.timer) { stopPlayer(); return; }
  if (player.step >= player.data.moves.length) go(0);
  $("#p-play").innerHTML = "&#10074;&#10074; Pause";
  const tick = () => { if (player.step >= player.data.moves.length) { stopPlayer(); return; } go(player.step + 1); };
  const delay = () => 1100 - Number($("#p-speed").value) * 100;
  player.timer = setInterval(tick, delay());
  $("#p-speed").oninput = () => { if (player.timer) { clearInterval(player.timer); player.timer = setInterval(tick, delay()); } };
}

document.querySelectorAll("nav button").forEach((b) => b.addEventListener("click", () => selectView(b.dataset.view)));
document.querySelectorAll(".tab").forEach((t) => t.addEventListener("click", () => selectTab(t.dataset.tab)));
$("#p-first").addEventListener("click", () => { stopPlayer(); go(0); });
$("#p-prev").addEventListener("click", () => { stopPlayer(); go(player.step - 1); });
$("#p-next").addEventListener("click", () => { stopPlayer(); go(player.step + 1); });
$("#p-last").addEventListener("click", () => { stopPlayer(); go(player.data.moves.length); });
$("#p-play").addEventListener("click", togglePlay);
selectView("hanoi");
