/* Python course animations. */
function anCode(H, lines, x, y, size) {
  var c = H.el("an-code", lines.map(function (l) { return "<div>" + l + "</div>"; }).join(""));
  if (size) { c.style.fontSize = size + "px"; c.style.lineHeight = Math.round(size * 1.55) + "px"; }
  H.put(c, x, y, 1); return c;
}
function anHi(code, k) { [].forEach.call(code.children, function (d, n) { d.classList.toggle("an-on", n === k); }); }

ANIM.def("1.2", ANIM_DIVMOD({op: "//", lang: "Python", code: [
  'hours   = total <span class="k">//</span> 3600  <span class="c"># full hours</span>',
  'left    = total <span class="lo">%</span> 3600   <span class="c"># what is left: 61</span>',
  'minutes = left <span class="k">//</span> 60     <span class="c"># full minutes</span>',
  'seconds = left <span class="lo">%</span> 60      <span class="c"># seconds left</span>']}));

/* 1.3 variables are labels on values */
ANIM.def("1.3", {
  title: "Variables are labels on values",
  dur: 34,
  checks: [
    {t: 7.9, q: "<code>cost = price</code>. What happens?", opts: ["A second label goes on the same 4.5", "4.5 is copied into a new value", "price is renamed to cost"], a: 0, why: "Assignment sticks a name on a value. Nothing is copied."},
    {t: 20.9, q: "What does <code>print(cost)</code> show?", opts: ["4.5", "9.0", "An error"], a: 0, why: "Only the label price moved to 9.0. cost is still on 4.5."}],
  chaps: [[0, "price = 4.5"], [7, "cost = price"], [13, "price = price * 2"], [21, "print(cost)"]],
  caps: [[0, "Watch what each line does to the names and the values"],
    [2, "<code>price = 4.5</code> makes the value 4.5 and sticks the label <code>price</code> on it"],
    [7, "<code>cost = price</code> sticks a second label on the same value. Nothing is copied."],
    [13, "<code>price = price * 2</code>: Python works out the right side first. 4.5 × 2 is 9.0"],
    [17.6, "Then the label <code>price</code> moves to the new value"],
    [21, "<code>print(cost)</code> shows 4.5: the label <code>cost</code> never moved"],
    [27, "<code>=</code> moves a label. It never changes the value the label was on."]],
  build: function (stage, H) {
    var put = H.put, prog = H.prog, lerp = H.lerp;
    var code = anCode(H, ["price = 4.5", "cost = price", "price = <span class=\"k\">price * 2</span>", "print(cost)"], 40, 30, 28);
    var V1 = [130, 400], V2 = [480, 400];
    var v1 = H.el("an-val", "4.5"), v2 = H.el("an-val", "9.0");
    [v1, v2].forEach(function (v) { v.style.width = "180px"; v.style.height = "104px"; });
    var lv = H.el("an-lbl", "values");
    var tp = H.el("an-name b", "price"), tc = H.el("an-name", "cost");
    var calc = H.el("an-eq", "<code>4.5 * 2</code> = <b style=\"color:var(--blue)\">9.0</b>");
    var out = H.el("an-out", "<span>Output</span>4.5");
    function slot(v, k) { return [v[0] + 14, v[1] - 56 - 54 * k]; }
    return function (t) {
      put(code, 40, 30, 1);
      var hl = t < 2 ? -1 : t < 7 ? 0 : t < 13 ? 1 : t < 21 ? 2 : t < 27 ? 3 : -1; anHi(code, hl);
      put(lv, 40, 530, prog(t, 2.6, 3));
      put(v1, V1[0], V1[1], prog(t, 2.6, 3.1)); put(v2, V2[0], V2[1], prog(t, 16, 16.6));
      var a = prog(t, 4, 5.5), m = prog(t, 18, 19.5), pS = slot(V1, 0), pD = slot(V2, 0);
      var px = lerp(lerp(40, pS[0], a), pD[0], m), py = lerp(lerp(270, pS[1], a), pD[1], m) - 30 * Math.sin(Math.PI * m);
      put(tp, px, py, prog(t, 3, 3.4));
      var b = prog(t, 9, 10.5), d = prog(t, 19.5, 20.3), c1 = slot(V1, 1), c0 = slot(V1, 0);
      put(tc, lerp(lerp(40, c1[0], b), c0[0], d), lerp(lerp(270, c1[1], b), c0[1], d), prog(t, 8, 8.4));
      tc.style.boxShadow = (t > 22 && t < 25.5) ? "0 0 0 8px var(--an-lo-soft)" : "none";
      put(calc, 470, 250, prog(t, 14, 14.5) * (1 - prog(t, 20.5, 21)));
      put(out, 40, 600, prog(t, 22.5, 23));
      var g = t > 27 ? "0 0 0 8px var(--blue-soft)" : "none"; v1.style.boxShadow = g; v2.style.boxShadow = g;
    };
  }
});

/* 2.2 slicing: the numbers are marks between the letters */
ANIM.def("2.2", {
  title: "Slices cut between marks",
  dur: 36,
  checks: [
    {t: 11.4, q: "What is <code>s[1:4]</code>?", opts: ["'YTH'", "'PYTH'", "'YTHO'"], a: 0, why: "Between mark 1 and mark 4 are Y, T and H. The end mark is not included."},
    {t: 26.4, q: "What is <code>s[-2:]</code>?", opts: ["'ON'", "'N'", "'HO'"], a: 0, why: "Mark -2 is two marks from the end, so the slice holds the last two letters."}],
  chaps: [[0, "The marks"], [8, "s[1:4]"], [16, "s[:3] + s[3:]"], [24, "Negative marks"]],
  caps: [[0, "<code>s = 'PYTHON'</code> has 6 letters"],
    [1.2, "Number the marks <b>between</b> the letters, not the letters: 0 to 6"],
    [8, "<code>s[1:4]</code> takes what lies between mark 1 and mark 4"],
    [11.5, "That is <code>'YTH'</code>. Its length is 4 − 1 = 3"],
    [16, "<code>s[:3]</code> runs from the start to mark 3; <code>s[3:]</code> from mark 3 to the end"],
    [19.5, "Joined, they give back the whole string: nothing lost, nothing repeated"],
    [24, "Negative numbers count marks from the end"],
    [26.5, "<code>s[-2:]</code> starts two marks from the end: <code>'ON'</code>"],
    [31, "start is included, end is not: a slice is the part between two marks"]],
  build: function (stage, H) {
    var put = H.put, prog = H.prog, X0 = 130, CW = 90, CY = 232, k;
    var top = H.el("an-eq", "<code>s = 'PYTHON'</code>");
    var ex = ["s[1:4]", "s[:3] + s[3:]", "s[-2:]"].map(function (e) { return H.el("an-eq", "<code style=\"font-size:40px;font-weight:600\">" + e + "</code>"); });
    function band(cls) { var b = H.el("an-band", null); b.style.background = cls; b.style.height = "104px"; return b; }
    var bA = band("var(--blue-soft)"), bB = band("var(--an-lo-soft)"), bC = band("var(--an-lo-soft)");
    var cells = "PYTHON".split("").map(function (ch) { var c = H.el("an-cell", ch); c.style.background = "transparent"; c.style.borderColor = "transparent"; return c; });
    var ticks = [], nums = [], negs = [];
    for (k = 0; k <= 6; k++) { ticks.push(H.el("an-tick", null)); nums.push(H.el("an-num", String(k))); if (k < 6) { var n = H.el("an-num", String(k - 6)); n.style.color = "var(--an-lo)"; negs.push(n); } }
    var r1 = H.el("an-big-t", "<code>'YTH'</code>"), r2 = H.el("an-big-t", "<code><span style=\"color:var(--blue)\">'PYT'</span> + <span style=\"color:var(--an-lo)\">'HON'</span></code>"),
      r2b = H.el("an-eq", "= <code>'PYTHON'</code>"), r3 = H.el("an-big-t", "<code style=\"color:var(--an-lo)\">'ON'</code>");
    function bandAt(b, a, z, o) { b.style.width = (CW * (z - a)) + "px"; put(b, X0 + CW * a, CY, o); }
    return function (t) {
      put(top, 40, 36, 1);
      put(ex[0], 40, 112, H.vis(t, 8, 16)); put(ex[1], 40, 112, H.vis(t, 16, 24)); put(ex[2], 40, 112, H.vis(t, 26, 99));
      cells.forEach(function (c, i) {
        var lift = (i >= 1 && i < 4) ? -14 * prog(t, 10.5, 11) * (1 - prog(t, 15.5, 16)) : 0;
        put(c, X0 + CW * i, CY + 4 + lift, prog(t, .1, .6));
      });
      for (k = 0; k <= 6; k++) {
        var pick = (t > 8.5 && t < 16 && (k === 1 || k === 4)) || (t > 16.5 && t < 24 && k === 3) || (t > 26.5 && k === 4);
        ticks[k].style.background = pick ? (t > 24 ? "var(--an-lo)" : "var(--blue)") : "var(--muted)";
        ticks[k].style.width = pick ? "8px" : "4px";
        put(ticks[k], X0 + CW * k - (pick ? 4 : 2), CY - 16, prog(t, 1.5 + .3 * k, 1.9 + .3 * k));
        put(nums[k], X0 + CW * k - 30, CY + 128, prog(t, 1.5 + .3 * k, 1.9 + .3 * k));
        if (k < 6) put(negs[k], X0 + CW * k - 30, CY + 176, prog(t, 24 + .25 * k, 24.4 + .25 * k));
      }
      bandAt(bA, t < 16 ? 1 : 0, t < 16 ? 4 : 3, t < 16 ? H.vis(t, 9.5, 16) : H.vis(t, 16.5, 24));
      bandAt(bB, 3, 6, H.vis(t, 18, 24)); bandAt(bC, 4, 6, prog(t, 27, 27.5));
      put(r1, X0, 500, H.vis(t, 11.5, 16)); put(r2, X0, 500, H.vis(t, 19.5, 24)); put(r2b, X0, 570, H.vis(t, 20.5, 24)); put(r3, X0, 500, prog(t, 28, 28.5));
    };
  },
  tryit: {
    label: "<code>s = 'PYTHON'</code>. Type a slice, like <code>1:4</code>, <code>:3</code> or <code>-2:</code>",
    value: "1:4",
    run: function (v) {
      var s = "PYTHON", m = /^\s*(-?\d*)\s*:\s*(-?\d*)\s*$/.exec(v);
      if (!m) return "<p class=\"an-err\">Type start:end, for example 1:4. Leave a side empty to mean the start or the end.</p>";
      function at(x, d) { if (x === "") return d; var n = Number(x); if (n < 0) n += s.length; return Math.max(0, Math.min(s.length, n)); }
      var a = at(m[1], 0), b = at(m[2], s.length), r = a < b ? s.slice(a, b) : "";
      var row = s.split("").map(function (ch, i) { return i >= a && i < b ? "<b class=\"an-b\">" + ch + "</b>" : "<span style=\"opacity:.45\">" + ch + "</span>"; }).join(" ");
      return "<ol class=\"an-rows\"><li><span>" + row + "</span><span>between mark " + a + " and mark " + b + "</span></li></ol><p class=\"an-res\"><code>s[" + ANIM.H.esc(m[1]) + ":" + ANIM.H.esc(m[2]) + "]</code> is <code>'" + r + "'</code></p>";
    }
  }
});

/* 5.5 a for loop, one item at a time */
ANIM.def("5.5", {
  title: "A for loop, one item at a time",
  dur: 34,
  checks: [
    {t: 17.3, q: "total is 3 and n is 1. What is total after the indented line?", opts: ["4", "1", "3"], a: 0, why: "total = total + n is 3 + 1."},
    {t: 28.9, q: "What does <code>print(total)</code> show?", opts: ["8", "4", "3, 1, 4"], a: 0, why: "3 + 1 + 4 is 8, and print runs once, after the loop."}],
  chaps: [[0, "Start"], [6, "Round 1"], [13, "Round 2"], [20, "Round 3"], [27, "After the loop"]],
  caps: [[0, "A for loop gives each item of the list a name, one at a time"],
    [3, "<code>total = 0</code> starts the running total at 0"],
    [6, "Round 1: <code>n</code> is the first item, 3"],
    [9, "The indented line runs: <code>total = 0 + 3</code>, so total is 3"],
    [13, "Round 2: <code>n</code> moves on to the next item, 1"],
    [16, "<code>total = 3 + 1</code>, so total is 4"],
    [20, "Round 3: <code>n</code> is 4"],
    [23, "<code>total = 4 + 4</code>, so total is 8"],
    [27, "No items left, so the loop ends and the program moves on"],
    [29, "<code>print(total)</code> shows 8"],
    [31, "The indented block ran once per item, with <code>n</code> holding that item"]],
  build: function (stage, H) {
    var put = H.put, prog = H.prog, lerp = H.lerp, L = [3, 1, 4], R = [6, 13, 20];
    var code = anCode(H, ["total = 0", "<span class=\"k\">for</span> n <span class=\"k\">in</span> [3, 1, 4]:", "    total = total + n", "print(total)"], 40, 24, 28);
    var cells = L.map(function (v) { var c = H.el("an-cell", String(v)); c.style.width = "96px"; c.style.height = "84px"; c.style.fontSize = "44px"; return c; });
    var ptr = H.el("an-name b", "n ▼");
    var tn = H.el("an-name b", "n"), tt = H.el("an-name", "total");
    var vn = H.el("an-val", ""), vt = H.el("an-val", "");
    [vn, vt].forEach(function (v) { v.style.width = "150px"; v.style.height = "86px"; });
    var rows = L.map(function () { return H.el("an-q", ""); });
    var out = H.el("an-out", "<span>Output</span>8");
    return function (t) {
      put(code, 40, 24, 1);
      var hl = -1, r, k;
      if (t >= 3 && t < 6) hl = 0;
      for (r = 0; r < 3; r++) { if (t >= R[r] && t < R[r] + 3) hl = 1; if (t >= R[r] + 3 && t < R[r] + 7) hl = 2; }
      if (t >= 27 && t < 28.6) hl = 1; if (t >= 28.6 && t < 31) hl = 3; anHi(code, hl);
      cells.forEach(function (c, i) { put(c, 260 + 110 * i, 300, prog(t, .3, .8)); c.style.borderColor = "var(--line)"; });
      var cur = -1; for (r = 0; r < 3; r++) if (t >= R[r]) cur = r;
      if (cur >= 0 && t < 27) cells[cur].style.borderColor = "var(--blue)";
      var px = 260;
      for (r = 0; r < 3; r++) px = lerp(px, 260 + 110 * r, prog(t, R[r], R[r] + 1));
      px = lerp(px, 590, prog(t, 27, 28));
      put(ptr, px + 8, 246, prog(t, 5.6, 6) * (1 - prog(t, 27.6, 28.2)));
      put(tn, 150, 450, prog(t, 5.6, 6)); put(vn, 230, 430, prog(t, 5.6, 6));
      put(tt, 420, 450, prog(t, 3, 3.4)); put(vt, 540, 430, prog(t, 3, 3.4));
      var nv = "", tv = 0;
      for (r = 0; r < 3; r++) { if (t >= R[r] + 1.2) nv = String(L[r]); if (t >= R[r] + 4.5) tv += L[r]; }
      vn.textContent = nv; vt.textContent = String(tv);
      vn.style.boxShadow = R.some(function (s) { return t >= s + 1.2 && t < s + 2.6; }) ? "0 0 0 8px var(--blue-soft)" : "none";
      vt.style.boxShadow = R.some(function (s) { return t >= s + 4.5 && t < s + 5.9; }) ? "0 0 0 8px var(--an-lo-soft)" : "none";
      var run = 0;
      for (k = 0; k < 3; k++) {
        var before = run; run += L[k];
        rows[k].innerHTML = "<i style=\"width:130px\">round " + (k + 1) + "</i>n is <b style=\"color:var(--blue)\">" + L[k] + "</b>, total = " + before + " + " + L[k] + " = <b style=\"color:var(--an-lo)\">" + run + "</b>";
        put(rows[k], 40, 552 + 42 * k, prog(t, R[k] + 5, R[k] + 5.5) * (t > 29 ? .7 : 1));
      }
      put(out, 560, 660, prog(t, 29, 29.5));
    };
  },
  tryit: {
    label: "Type your own list of numbers, separated by commas",
    value: "3, 1, 4",
    run: function (v) {
      var parts = v.split(",").map(function (x) { return x.trim(); }).filter(function (x) { return x !== ""; });
      if (!parts.length) return "<p class=\"an-err\">Type at least one number, like 3, 1, 4.</p>";
      if (parts.length > 12) return "<p class=\"an-err\">Keep it to 12 numbers or fewer.</p>";
      if (!parts.every(function (x) { return /^-?\d+(\.\d+)?$/.test(x); })) return "<p class=\"an-err\">Use numbers only, like 3, 1, 4.</p>";
      var total = 0, rows = parts.map(function (x, i) {
        var n = Number(x), before = total; total = Math.round((total + n) * 1e9) / 1e9;
        return "<li><span>round " + (i + 1) + ": n is <b class=\"an-b\">" + x + "</b></span><span>total = " + before + " + " + x + " = <b class=\"an-l\">" + total + "</b></span></li>";
      });
      return "<ol class=\"an-rows\">" + rows.join("") + "</ol><p class=\"an-res\">The loop ran " + parts.length + (parts.length === 1 ? " time" : " times") + ". print(total) shows " + total + "</p>";
    }
  }
});
