/* Python course animations. */
function anCode(H, lines, x, y, size) {
  var c = H.el(
    "an-code",
    lines
      .map(function (l) {
        return "<div>" + l + "</div>";
      })
      .join(""),
  );
  if (size) {
    c.style.fontSize = size + "px";
    c.style.lineHeight = Math.round(size * 1.55) + "px";
  }
  H.put(c, x, y, 1);
  return c;
}
function anHi(code, k) {
  [].forEach.call(code.children, function (d, n) {
    d.classList.toggle("an-on", n === k);
  });
}

ANIM.def(
  "1.2",
  ANIM_DIVMOD({
    op: "//",
    lang: "Python",
    code: [
      'hours   = total <span class="k">//</span> 3600  <span class="c"># full hours</span>',
      'left    = total <span class="lo">%</span> 3600   <span class="c"># what is left: 61</span>',
      'minutes = left <span class="k">//</span> 60     <span class="c"># full minutes</span>',
      'seconds = left <span class="lo">%</span> 60      <span class="c"># seconds left</span>',
    ],
  }),
);

/* 1.3 variables are labels on values */
ANIM.def("1.3", {
  title: "Variables are labels on values",
  dur: 34,
  checks: [
    {
      t: 7.9,
      q: "<code>cost = price</code>. What happens?",
      opts: [
        "A second label goes on the same 4.5",
        "4.5 is copied into a new value",
        "price is renamed to cost",
      ],
      a: 0,
      why: "Assignment sticks a name on a value. Nothing is copied.",
    },
    {
      t: 20.9,
      q: "What does <code>print(cost)</code> show?",
      opts: ["4.5", "9.0", "An error"],
      a: 0,
      why: "Only the label price moved to 9.0. cost is still on 4.5.",
    },
  ],
  chaps: [
    [0, "price = 4.5"],
    [7, "cost = price"],
    [13, "price = price * 2"],
    [21, "print(cost)"],
  ],
  caps: [
    [0, "Watch what each line does to the names and the values"],
    [2, "<code>price = 4.5</code> makes the value 4.5 and sticks the label <code>price</code> on it"],
    [7, "<code>cost = price</code> sticks a second label on the same value. Nothing is copied."],
    [13, "<code>price = price * 2</code>: Python works out the right side first. 4.5 × 2 is 9.0"],
    [17.6, "Then the label <code>price</code> moves to the new value"],
    [21, "<code>print(cost)</code> shows 4.5: the label <code>cost</code> never moved"],
    [27, "<code>=</code> moves a label. It never changes the value the label was on."],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      lerp = H.lerp;
    var code = anCode(
      H,
      ["price = 4.5", "cost = price", 'price = <span class="k">price * 2</span>', "print(cost)"],
      40,
      30,
      28,
    );
    var V1 = [130, 400],
      V2 = [480, 400];
    var v1 = H.el("an-val", "4.5"),
      v2 = H.el("an-val", "9.0");
    [v1, v2].forEach(function (v) {
      v.style.width = "180px";
      v.style.height = "104px";
    });
    var lv = H.el("an-lbl", "values");
    var tp = H.el("an-name b", "price"),
      tc = H.el("an-name", "cost");
    var calc = H.el("an-eq", '<code>4.5 * 2</code> = <b style="color:var(--blue)">9.0</b>');
    var out = H.el("an-out", "<span>Output</span>4.5");
    function slot(v, k) {
      return [v[0] + 14, v[1] - 56 - 54 * k];
    }
    return function (t) {
      put(code, 40, 30, 1);
      var hl = t < 2 ? -1 : t < 7 ? 0 : t < 13 ? 1 : t < 21 ? 2 : t < 27 ? 3 : -1;
      anHi(code, hl);
      put(lv, 40, 530, prog(t, 2.6, 3));
      put(v1, V1[0], V1[1], prog(t, 2.6, 3.1));
      put(v2, V2[0], V2[1], prog(t, 16, 16.6));
      var a = prog(t, 4, 5.5),
        m = prog(t, 18, 19.5),
        pS = slot(V1, 0),
        pD = slot(V2, 0);
      var px = lerp(lerp(40, pS[0], a), pD[0], m),
        py = lerp(lerp(270, pS[1], a), pD[1], m) - 30 * Math.sin(Math.PI * m);
      put(tp, px, py, prog(t, 3, 3.4));
      var b = prog(t, 9, 10.5),
        d = prog(t, 19.5, 20.3),
        c1 = slot(V1, 1),
        c0 = slot(V1, 0);
      put(tc, lerp(lerp(40, c1[0], b), c0[0], d), lerp(lerp(270, c1[1], b), c0[1], d), prog(t, 8, 8.4));
      tc.style.boxShadow = t > 22 && t < 25.5 ? "0 0 0 8px var(--an-lo-soft)" : "none";
      put(calc, 470, 250, prog(t, 14, 14.5) * (1 - prog(t, 20.5, 21)));
      put(out, 40, 600, prog(t, 22.5, 23));
      var g = t > 27 ? "0 0 0 8px var(--blue-soft)" : "none";
      v1.style.boxShadow = g;
      v2.style.boxShadow = g;
    };
  },
});

/* 2.2 slicing: the numbers are marks between the letters */
ANIM.def("2.2", {
  title: "Slices cut between marks",
  dur: 36,
  checks: [
    {
      t: 11.4,
      q: "What is <code>s[1:4]</code>?",
      opts: ["'YTH'", "'PYTH'", "'YTHO'"],
      a: 0,
      why: "Between mark 1 and mark 4 are Y, T and H. The end mark is not included.",
    },
    {
      t: 26.4,
      q: "What is <code>s[-2:]</code>?",
      opts: ["'ON'", "'N'", "'HO'"],
      a: 0,
      why: "Mark -2 is two marks from the end, so the slice holds the last two letters.",
    },
  ],
  chaps: [
    [0, "The marks"],
    [8, "s[1:4]"],
    [16, "s[:3] + s[3:]"],
    [24, "Negative marks"],
  ],
  caps: [
    [0, "<code>s = 'PYTHON'</code> has 6 letters"],
    [1.2, "Number the marks <b>between</b> the letters, not the letters: 0 to 6"],
    [8, "<code>s[1:4]</code> takes what lies between mark 1 and mark 4"],
    [11.5, "That is <code>'YTH'</code>. Its length is 4 − 1 = 3"],
    [16, "<code>s[:3]</code> runs from the start to mark 3; <code>s[3:]</code> from mark 3 to the end"],
    [19.5, "Joined, they give back the whole string: nothing lost, nothing repeated"],
    [24, "Negative numbers count marks from the end"],
    [26.5, "<code>s[-2:]</code> starts two marks from the end: <code>'ON'</code>"],
    [31, "start is included, end is not: a slice is the part between two marks"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      X0 = 130,
      CW = 90,
      CY = 232,
      k;
    var top = H.el("an-eq", "<code>s = 'PYTHON'</code>");
    var ex = ["s[1:4]", "s[:3] + s[3:]", "s[-2:]"].map(function (e) {
      return H.el("an-eq", '<code style="font-size:40px;font-weight:600">' + e + "</code>");
    });
    function band(cls) {
      var b = H.el("an-band", null);
      b.style.background = cls;
      b.style.height = "104px";
      return b;
    }
    var bA = band("var(--blue-soft)"),
      bB = band("var(--an-lo-soft)"),
      bC = band("var(--an-lo-soft)");
    var cells = "PYTHON".split("").map(function (ch) {
      var c = H.el("an-cell", ch);
      c.style.background = "transparent";
      c.style.borderColor = "transparent";
      return c;
    });
    var ticks = [],
      nums = [],
      negs = [];
    for (k = 0; k <= 6; k++) {
      ticks.push(H.el("an-tick", null));
      nums.push(H.el("an-num", String(k)));
      if (k < 6) {
        var n = H.el("an-num", String(k - 6));
        n.style.color = "var(--an-lo)";
        negs.push(n);
      }
    }
    var r1 = H.el("an-big-t", "<code>'YTH'</code>"),
      r2 = H.el(
        "an-big-t",
        "<code><span style=\"color:var(--blue)\">'PYT'</span> + <span style=\"color:var(--an-lo)\">'HON'</span></code>",
      ),
      r2b = H.el("an-eq", "= <code>'PYTHON'</code>"),
      r3 = H.el("an-big-t", "<code style=\"color:var(--an-lo)\">'ON'</code>");
    function bandAt(b, a, z, o) {
      b.style.width = CW * (z - a) + "px";
      put(b, X0 + CW * a, CY, o);
    }
    return function (t) {
      put(top, 40, 36, 1);
      put(ex[0], 40, 112, H.vis(t, 8, 16));
      put(ex[1], 40, 112, H.vis(t, 16, 24));
      put(ex[2], 40, 112, H.vis(t, 26, 99));
      cells.forEach(function (c, i) {
        var lift = i >= 1 && i < 4 ? -14 * prog(t, 10.5, 11) * (1 - prog(t, 15.5, 16)) : 0;
        put(c, X0 + CW * i, CY + 4 + lift, prog(t, 0.1, 0.6));
      });
      for (k = 0; k <= 6; k++) {
        var pick =
          (t > 8.5 && t < 16 && (k === 1 || k === 4)) ||
          (t > 16.5 && t < 24 && k === 3) ||
          (t > 26.5 && k === 4);
        ticks[k].style.background = pick ? (t > 24 ? "var(--an-lo)" : "var(--blue)") : "var(--muted)";
        ticks[k].style.width = pick ? "8px" : "4px";
        put(ticks[k], X0 + CW * k - (pick ? 4 : 2), CY - 16, prog(t, 1.5 + 0.3 * k, 1.9 + 0.3 * k));
        put(nums[k], X0 + CW * k - 30, CY + 128, prog(t, 1.5 + 0.3 * k, 1.9 + 0.3 * k));
        if (k < 6) put(negs[k], X0 + CW * k - 30, CY + 176, prog(t, 24 + 0.25 * k, 24.4 + 0.25 * k));
      }
      bandAt(bA, t < 16 ? 1 : 0, t < 16 ? 4 : 3, t < 16 ? H.vis(t, 9.5, 16) : H.vis(t, 16.5, 24));
      bandAt(bB, 3, 6, H.vis(t, 18, 24));
      bandAt(bC, 4, 6, prog(t, 27, 27.5));
      put(r1, X0, 500, H.vis(t, 11.5, 16));
      put(r2, X0, 500, H.vis(t, 19.5, 24));
      put(r2b, X0, 570, H.vis(t, 20.5, 24));
      put(r3, X0, 500, prog(t, 28, 28.5));
    };
  },
  tryit: {
    label:
      "<code>s = 'PYTHON'</code>. Type a slice, like <code>1:4</code>, <code>:3</code> or <code>-2:</code>",
    value: "1:4",
    run: function (v) {
      var s = "PYTHON",
        m = /^\s*(-?\d*)\s*:\s*(-?\d*)\s*$/.exec(v);
      if (!m)
        return '<p class="an-err">Type start:end, for example 1:4. Leave a side empty to mean the start or the end.</p>';
      function at(x, d) {
        if (x === "") return d;
        var n = Number(x);
        if (n < 0) n += s.length;
        return Math.max(0, Math.min(s.length, n));
      }
      var a = at(m[1], 0),
        b = at(m[2], s.length),
        r = a < b ? s.slice(a, b) : "";
      var row = s
        .split("")
        .map(function (ch, i) {
          return i >= a && i < b
            ? '<b class="an-b">' + ch + "</b>"
            : '<span style="opacity:.45">' + ch + "</span>";
        })
        .join(" ");
      return (
        '<ol class="an-rows"><li><span>' +
        row +
        "</span><span>between mark " +
        a +
        " and mark " +
        b +
        '</span></li></ol><p class="an-res"><code>s[' +
        ANIM.H.esc(m[1]) +
        ":" +
        ANIM.H.esc(m[2]) +
        "]</code> is <code>'" +
        r +
        "'</code></p>"
      );
    },
  },
});

/* 5.5 a for loop, one item at a time */
ANIM.def("5.5", {
  title: "A for loop, one item at a time",
  dur: 34,
  checks: [
    {
      t: 17.3,
      q: "total is 3 and n is 1. What is total after the indented line?",
      opts: ["4", "1", "3"],
      a: 0,
      why: "total = total + n is 3 + 1.",
    },
    {
      t: 28.9,
      q: "What does <code>print(total)</code> show?",
      opts: ["8", "4", "3, 1, 4"],
      a: 0,
      why: "3 + 1 + 4 is 8, and print runs once, after the loop.",
    },
  ],
  chaps: [
    [0, "Start"],
    [6, "Round 1"],
    [13, "Round 2"],
    [20, "Round 3"],
    [27, "After the loop"],
  ],
  caps: [
    [0, "A for loop gives each item of the list a name, one at a time"],
    [3, "<code>total = 0</code> starts the running total at 0"],
    [6, "Round 1: <code>n</code> is the first item, 3"],
    [9, "The indented line runs: <code>total = 0 + 3</code>, so total is 3"],
    [13, "Round 2: <code>n</code> moves on to the next item, 1"],
    [16, "<code>total = 3 + 1</code>, so total is 4"],
    [20, "Round 3: <code>n</code> is 4"],
    [23, "<code>total = 4 + 4</code>, so total is 8"],
    [27, "No items left, so the loop ends and the program moves on"],
    [29, "<code>print(total)</code> shows 8"],
    [31, "The indented block ran once per item, with <code>n</code> holding that item"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      lerp = H.lerp,
      L = [3, 1, 4],
      R = [6, 13, 20];
    var code = anCode(
      H,
      [
        "total = 0",
        '<span class="k">for</span> n <span class="k">in</span> [3, 1, 4]:',
        "    total = total + n",
        "print(total)",
      ],
      40,
      24,
      28,
    );
    var cells = L.map(function (v) {
      var c = H.el("an-cell", String(v));
      c.style.width = "96px";
      c.style.height = "84px";
      c.style.fontSize = "44px";
      return c;
    });
    var ptr = H.el("an-name b", "n ▼");
    var tn = H.el("an-name b", "n"),
      tt = H.el("an-name", "total");
    var vn = H.el("an-val", ""),
      vt = H.el("an-val", "");
    [vn, vt].forEach(function (v) {
      v.style.width = "150px";
      v.style.height = "86px";
    });
    var rows = L.map(function () {
      return H.el("an-q", "");
    });
    var out = H.el("an-out", "<span>Output</span>8");
    return function (t) {
      put(code, 40, 24, 1);
      var hl = -1,
        r,
        k;
      if (t >= 3 && t < 6) hl = 0;
      for (r = 0; r < 3; r++) {
        if (t >= R[r] && t < R[r] + 3) hl = 1;
        if (t >= R[r] + 3 && t < R[r] + 7) hl = 2;
      }
      if (t >= 27 && t < 28.6) hl = 1;
      if (t >= 28.6 && t < 31) hl = 3;
      anHi(code, hl);
      cells.forEach(function (c, i) {
        put(c, 260 + 110 * i, 300, prog(t, 0.3, 0.8));
        c.style.borderColor = "var(--line)";
      });
      var cur = -1;
      for (r = 0; r < 3; r++) if (t >= R[r]) cur = r;
      if (cur >= 0 && t < 27) cells[cur].style.borderColor = "var(--blue)";
      var px = 260;
      for (r = 0; r < 3; r++) px = lerp(px, 260 + 110 * r, prog(t, R[r], R[r] + 1));
      px = lerp(px, 590, prog(t, 27, 28));
      put(ptr, px + 8, 246, prog(t, 5.6, 6) * (1 - prog(t, 27.6, 28.2)));
      put(tn, 150, 450, prog(t, 5.6, 6));
      put(vn, 230, 430, prog(t, 5.6, 6));
      put(tt, 420, 450, prog(t, 3, 3.4));
      put(vt, 540, 430, prog(t, 3, 3.4));
      var nv = "",
        tv = 0;
      for (r = 0; r < 3; r++) {
        if (t >= R[r] + 1.2) nv = String(L[r]);
        if (t >= R[r] + 4.5) tv += L[r];
      }
      vn.textContent = nv;
      vt.textContent = String(tv);
      vn.style.boxShadow = R.some(function (s) {
        return t >= s + 1.2 && t < s + 2.6;
      })
        ? "0 0 0 8px var(--blue-soft)"
        : "none";
      vt.style.boxShadow = R.some(function (s) {
        return t >= s + 4.5 && t < s + 5.9;
      })
        ? "0 0 0 8px var(--an-lo-soft)"
        : "none";
      var run = 0;
      for (k = 0; k < 3; k++) {
        var before = run;
        run += L[k];
        rows[k].innerHTML =
          '<i style="width:130px">round ' +
          (k + 1) +
          '</i>n is <b style="color:var(--blue)">' +
          L[k] +
          "</b>, total = " +
          before +
          " + " +
          L[k] +
          ' = <b style="color:var(--an-lo)">' +
          run +
          "</b>";
        put(rows[k], 40, 552 + 42 * k, prog(t, R[k] + 5, R[k] + 5.5) * (t > 29 ? 0.7 : 1));
      }
      put(out, 560, 660, prog(t, 29, 29.5));
    };
  },
  tryit: {
    label: "Type your own list of numbers, separated by commas",
    value: "3, 1, 4",
    run: function (v) {
      var parts = v
        .split(",")
        .map(function (x) {
          return x.trim();
        })
        .filter(function (x) {
          return x !== "";
        });
      if (!parts.length) return '<p class="an-err">Type at least one number, like 3, 1, 4.</p>';
      if (parts.length > 12) return '<p class="an-err">Keep it to 12 numbers or fewer.</p>';
      if (
        !parts.every(function (x) {
          return /^-?\d+(\.\d+)?$/.test(x);
        })
      )
        return '<p class="an-err">Use numbers only, like 3, 1, 4.</p>';
      var total = 0,
        rows = parts.map(function (x, i) {
          var n = Number(x),
            before = total;
          total = Math.round((total + n) * 1e9) / 1e9;
          return (
            "<li><span>round " +
            (i + 1) +
            ': n is <b class="an-b">' +
            x +
            "</b></span><span>total = " +
            before +
            " + " +
            x +
            ' = <b class="an-l">' +
            total +
            "</b></span></li>"
          );
        });
      return (
        '<ol class="an-rows">' +
        rows.join("") +
        '</ol><p class="an-res">The loop ran ' +
        parts.length +
        (parts.length === 1 ? " time" : " times") +
        ". print(total) shows " +
        total +
        "</p>"
      );
    },
  },
});

function anSpan(t, ranges) {
  for (var k = 0; k < ranges.length; k++) if (t >= ranges[k][0] && t < ranges[k][1]) return k;
  return -1;
}
function anCells(H, vals, cls) {
  var row = H.el(
    "an-lrow " + (cls || ""),
    vals
      .map(function (v) {
        return "<span>" + v + "</span>";
      })
      .join(""),
  );
  return row;
}

/* 2.4 two names, one list */
ANIM.def("2.4", {
  title: "Two names, one list",
  dur: 30,
  chaps: [
    [0, "b = a"],
    [10, "b[0] = 99"],
    [19, "a[:]"],
  ],
  checks: [
    {
      t: 14.9,
      q: "<code>b[0] = 99</code> ran. What does <code>print(a)</code> show?",
      opts: ["[99, 2, 3]", "[1, 2, 3]", "An error"],
      a: 0,
      why: "a and b are two labels on the same list, so a change through b is a change to a.",
    },
    {
      t: 25.9,
      q: "c is a copy made with <code>a[:]</code>, and <code>c[0] = 1</code> ran. What is a now?",
      opts: ["[99, 2, 3]", "[1, 2, 3]"],
      a: 0,
      why: "a[:] made a separate list, so changing c leaves a alone.",
    },
  ],
  caps: [
    [0, "Watch the labels and the list"],
    [2, "<code>a = [1, 2, 3]</code> makes a list and sticks the label a on it"],
    [6, "<code>b = a</code> sticks a second label on the same list. Nothing is copied."],
    [10, "<code>b[0] = 99</code> changes the list itself, so it changes for both labels"],
    [15, "<code>print(a)</code> shows [99, 2, 3], even though only b was used"],
    [19, "<code>a[:]</code> is a slice of the whole list: a second, separate list"],
    [22.5, "Now changing c leaves a alone"],
    [27, "Assignment shares a list; a[:] makes a new one"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      lerp = H.lerp;
    var code = anCode(
      H,
      ["a = [1, 2, 3]", "b = a", "b[0] = 99", "print(a)", "c = a[:]", "c[0] = 1"],
      40,
      24,
      24,
    );
    var L1 = H.el("an-lrow", ""),
      L2 = H.el("an-lrow", "");
    var ta = H.el("an-name b", "a"),
      tb = H.el("an-name", "b"),
      tc = H.el("an-name", "c");
    var out = H.el("an-out", "");
    function cells(el, vals, hot, p) {
      el.innerHTML = vals
        .map(function (v, i) {
          return (
            "<span" +
            (i === hot && p > 0 && p < 1 ? ' style="background:var(--an-hl)"' : "") +
            ">" +
            v +
            "</span>"
          );
        })
        .join("");
    }
    return function (t) {
      put(code, 40, 24, 1);
      anHi(
        code,
        anSpan(t, [
          [2, 6],
          [6, 10],
          [10, 15],
          [15, 19],
          [19, 22.5],
          [22.5, 27],
        ]),
      );
      var p1 = prog(t, 11, 12.5);
      cells(L1, [t >= 11.6 ? 99 : 1, 2, 3], 0, p1);
      put(L1, 220, 430, prog(t, 2.4, 2.9));
      L1.style.boxShadow = t >= 11 && t < 14 ? "0 0 0 9px var(--blue-soft)" : "none";
      put(ta, 230, 374, prog(t, 3, 3.4));
      var pb = prog(t, 7, 8.5);
      put(tb, lerp(40, 300, pb), lerp(300, 374, pb), prog(t, 6.4, 6.8));
      var p2 = prog(t, 23.5, 25);
      cells(L2, [t >= 24.1 ? 1 : 99, 2, 3], 0, p2);
      put(L2, 220, 580, prog(t, 20, 20.6));
      put(tc, 230, 524, prog(t, 20.6, 21));
      out.innerHTML = "<span>Output</span>[99, 2, 3]";
      put(out, 40, 670, prog(t, 15.4, 15.9) * (t < 19 ? 1 : 0.55));
    };
  },
});

/* 6.1 return hands a value back; print only shows it */
ANIM.def("6.1", {
  title: "return gives a value back; print only shows it",
  dur: 28,
  chaps: [
    [0, "double_r(5)"],
    [9, "double_p(5)"],
    [17, "print(x, y)"],
  ],
  checks: [
    {
      t: 13.9,
      q: "double_p printed 10. What does y hold?",
      opts: ["None", "10", "n * 2"],
      a: 0,
      why: "Without a return statement, a function gives back None.",
    },
    {
      t: 17.9,
      q: "What does <code>print(x, y)</code> show?",
      opts: ["10 None", "10 10", "None None"],
      a: 0,
      why: "x got the returned 10; y got None.",
    },
  ],
  caps: [
    [0, "Two functions that look alike: one returns, one prints"],
    [2, "<code>x = double_r(5)</code>: the 5 goes in, and return sends 10 back out"],
    [6.5, "The returned 10 is stored in x"],
    [9, "<code>y = double_p(5)</code>: this one prints 10 on the screen…"],
    [14, "…but returns nothing, so y gets None"],
    [18, "<code>print(x, y)</code> shows 10 None"],
    [22, "Use return to give a value back to the code that called; print only shows it to a person"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      lerp = H.lerp;
    var code = anCode(
      H,
      [
        '<span class="k">def</span> double_r(n):',
        '    <span class="k">return</span> n * 2',
        '<span class="k">def</span> double_p(n):',
        "    print(n * 2)",
        "x = double_r(5)",
        "y = double_p(5)",
        "print(x, y)",
      ],
      40,
      20,
      22,
    );
    function fbox(name, sub) {
      var b = H.el("an-box2", "<small>" + sub + "</small>" + name);
      b.style.width = "330px";
      return b;
    }
    var f1 = fbox("double_r(n)", "returns n * 2"),
      f2 = fbox("double_p(n)", "prints n * 2");
    var screen = H.el("an-box2", '<small>screen</small><span class="an-scr"></span>');
    screen.style.width = "330px";
    screen.style.height = "130px";
    var scr = screen.querySelector(".an-scr");
    var c5a = H.el("an-chip", "5"),
      c5b = H.el("an-chip", "5"),
      c10 = H.el("an-chip", "10"),
      c10p = H.el("an-chip", "10"),
      cNone = H.el("an-chip lo", "None");
    [c5a, c5b, c10, c10p, cNone].forEach(function (c) {
      c.style.fontSize = "28px";
    });
    var tx = H.el("an-name b", "x"),
      ty = H.el("an-name", "y"),
      vx = H.el("an-val", ""),
      vy = H.el("an-val", "");
    [vx, vy].forEach(function (v) {
      v.style.width = "150px";
      v.style.height = "70px";
      v.style.fontSize = "30px";
    });
    return function (t) {
      put(code, 40, 20, 1);
      anHi(
        code,
        anSpan(t, [
          [99, 99],
          [3, 6.5],
          [99, 99],
          [10, 14],
          [2, 9],
          [9, 17],
          [17, 22],
        ]),
      );
      put(f1, 40, 310, prog(t, 0.4, 0.9));
      put(f2, 420, 310, prog(t, 0.4, 0.9));
      f1.style.boxShadow = t >= 3.6 && t < 5.2 ? "0 0 0 9px var(--blue-soft)" : "none";
      f2.style.boxShadow = t >= 10.6 && t < 12.2 ? "0 0 0 9px var(--blue-soft)" : "none";
      put(screen, 420, 450, prog(t, 0.4, 0.9));
      put(tx, 40, 470, prog(t, 1, 1.4));
      put(vx, 110, 456, prog(t, 1, 1.4));
      put(ty, 40, 570, prog(t, 1, 1.4));
      put(vy, 110, 556, prog(t, 1, 1.4));
      var a = prog(t, 2.6, 3.6);
      put(c5a, lerp(120, 170, a), lerp(240, 330, a), prog(t, 2.4, 2.7) * (1 - prog(t, 3.6, 3.9)));
      var b = prog(t, 5, 6.5);
      put(c10, lerp(170, 130, b), lerp(330, 460, b), prog(t, 4.9, 5.2) * (1 - prog(t, 6.4, 6.6)));
      vx.textContent = t >= 6.5 ? "10" : "";
      var c = prog(t, 9.6, 10.6);
      put(c5b, lerp(500, 550, c), lerp(240, 330, c), prog(t, 9.4, 9.7) * (1 - prog(t, 10.6, 10.9)));
      var d = prog(t, 11.8, 13);
      put(c10p, lerp(560, 470, d), lerp(330, 500, d), prog(t, 11.7, 12) * (1 - prog(t, 12.9, 13.1)));
      var e = prog(t, 14, 15.5);
      put(cNone, lerp(560, 120, e), lerp(330, 560, e), prog(t, 13.9, 14.2) * (1 - prog(t, 15.4, 15.6)));
      vy.textContent = t >= 15.5 ? "None" : "";
      vy.style.color = "var(--an-lo)";
      scr.innerHTML = (t >= 13 ? "10" : "") + (t >= 18.4 ? "<br>10 None" : "");
    };
  },
});

/* 6.5 each call gets its own room */
ANIM.def("6.5", {
  title: "Each function call gets its own room",
  dur: 30,
  chaps: [
    [0, "A local total"],
    [18, "Return and assign"],
  ],
  checks: [
    {
      t: 14.3,
      q: "add(5) set a total of 5 inside the function. What does <code>print(total)</code> show?",
      opts: ["0", "5"],
      a: 0,
      why: "The function's total lived in its own room, which disappeared when add returned.",
    },
    {
      t: 23.9,
      q: "add now returns 5, and <code>total = add(total, 5)</code> stores it. What is total?",
      opts: ["5", "0"],
      a: 0,
      why: "The assignment at the top level puts the returned value into the top-level total.",
    },
  ],
  caps: [
    [0, "Each function call gets its own room for its variables"],
    [2, "<code>total = 0</code> lives at the top level, in the module's room"],
    [6, "Calling <code>add(5)</code> opens a new room, with n = 5"],
    [8.5, "<code>total = n</code> inside the function makes a new, local total in that room"],
    [12.5, "When add returns, its room and everything in it disappears"],
    [14.4, "So <code>print(total)</code> still shows the top-level 0"],
    [18, "To change total, return the new value and assign it at the top level"],
    [24, "<code>total = add(total, 5)</code> stores the returned 5"],
    [27, "Pass values in, return results out: the rooms stay separate"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      vis = H.vis;
    var cA = anCode(
      H,
      [
        "total = 0",
        '<span class="k">def</span> add(n):',
        "    total = n",
        '    <span class="k">return</span> total',
        "add(5)",
        "print(total)",
      ],
      40,
      20,
      24,
    );
    var cB = anCode(
      H,
      [
        "total = 0",
        '<span class="k">def</span> add(total, n):',
        '    <span class="k">return</span> total + n',
        "total = add(total, 5)",
        "print(total)",
      ],
      40,
      20,
      24,
    );
    function room(title) {
      var r = H.el("an-room", "<small>" + title + '</small><div class="an-vars"></div>');
      return r;
    }
    var g = room("top level (the module)"),
      f = room("inside add(…)");
    var gv = g.querySelector(".an-vars"),
      fv = f.querySelector(".an-vars");
    var out = H.el("an-out", "");
    function rows(list) {
      return list
        .map(function (r) {
          return (
            "<div><code>" +
            r[0] +
            "</code> = <b" +
            (r[2] ? ' style="color:var(--an-lo)"' : "") +
            ">" +
            r[1] +
            "</b></div>"
          );
        })
        .join("");
    }
    return function (t) {
      var oA = vis(t, 0, 18.4),
        oB = vis(t, 18, 99);
      put(cA, 40, 20, oA);
      put(cB, 40, 20, oB);
      anHi(
        cA,
        anSpan(t, [
          [2, 6],
          [99, 99],
          [8.5, 11],
          [11, 12.5],
          [6, 8.5],
          [14.4, 18],
        ]),
      );
      anHi(
        cB,
        anSpan(t, [
          [18.4, 20],
          [99, 99],
          [21.5, 23],
          [20, 21.5],
          [25.5, 28],
        ]),
      );
      put(g, 40, 330, prog(t, 2, 2.5));
      var gt = t >= 18 ? (t >= 24.4 ? "5" : "0") : "0";
      gv.innerHTML = rows([["total", gt, t >= 24.4 && t < 26]]);
      g.style.boxShadow = t >= 24.4 && t < 26 ? "0 0 0 9px var(--an-lo-soft)" : "none";
      var inA = t < 18,
        of = inA
          ? prog(t, 6.3, 6.8) * (1 - prog(t, 12.5, 13.3))
          : prog(t, 20.3, 20.8) * (1 - prog(t, 23.4, 24.2));
      put(f, 420, 330, of);
      if (inA)
        fv.innerHTML =
          rows([["n", "5"]].concat(t >= 9 ? [["total", "5", true]] : [])) +
          (t >= 11.2 ? '<div class="an-ret">returns 5</div>' : "");
      else
        fv.innerHTML =
          rows([
            ["total", "0"],
            ["n", "5"],
          ]) + (t >= 22 ? '<div class="an-ret">returns 0 + 5 = 5</div>' : "");
      out.innerHTML = "<span>Output</span>" + (t < 18 ? "0" : "5");
      put(out, 40, 660, t < 18 ? prog(t, 14.8, 15.2) * (1 - prog(t, 17.6, 18)) : prog(t, 26, 26.4));
    };
  },
});

/* 6.6 recursion: down to the base case, then back up */
ANIM.def("6.6", {
  title: "Recursion: down to the base case, back up with the answers",
  dur: 28,
  chaps: [
    [0, "Going down"],
    [10, "Base case"],
    [14, "Coming back up"],
  ],
  checks: [
    {
      t: 13.9,
      q: "fact(1) returned 1. What does fact(2) work out?",
      opts: ["2 × 1 = 2", "2 × 2 = 4", "1"],
      a: 0,
      why: "fact(2) was waiting for fact(1); now it can finish 2 × fact(1).",
    },
    {
      t: 19.9,
      q: "What does <code>print(fact(3))</code> show?",
      opts: ["6", "3", "1"],
      a: 0,
      why: "3 × fact(2) = 3 × 2 = 6.",
    },
  ],
  caps: [
    [0, "A recursive function calls itself on a smaller problem"],
    [2, "fact(3) needs fact(2) first, so it waits"],
    [6, "fact(2) needs fact(1), so it waits too"],
    [10, "fact(1) is the base case: it returns 1 without calling again"],
    [14, "Now the answers come back up: fact(2) is 2 × 1 = 2"],
    [17, "fact(3) is 3 × 2 = 6"],
    [20, "print shows 6"],
    [23, "Every recursive function needs a base case, and each call must move closer to it"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog,
      lerp = H.lerp;
    var code = anCode(
      H,
      [
        '<span class="k">def</span> fact(n):',
        '    <span class="k">if</span> n == 1:',
        '        <span class="k">return</span> 1',
        '    <span class="k">return</span> n * fact(n - 1)',
        "print(fact(3))",
      ],
      40,
      20,
      24,
    );
    var frames = [3, 2, 1].map(function (n) {
      var b = H.el("an-box2", "");
      b.style.width = "520px";
      return b;
    });
    var chips = [H.el("an-chip lo", "1"), H.el("an-chip lo", "2"), H.el("an-chip lo", "6")];
    chips.forEach(function (c) {
      c.style.fontSize = "28px";
    });
    var out = H.el("an-out", "<span>Output</span>6");
    var Y = [300, 400, 500],
      T0 = [2, 6, 10];
    return function (t) {
      put(code, 40, 20, 1);
      anHi(
        code,
        anSpan(t, [
          [99, 99],
          [10, 11.5],
          [11.5, 14],
          [2, 10],
          [20, 23],
        ]),
      );
      frames.forEach(function (fr, k) {
        var n = 3 - k,
          o = prog(t, T0[k], T0[k] + 0.5),
          gone = [17.5, 15, 14][k];
        put(fr, 60 + 40 * k, Y[k], o * (1 - 0.6 * prog(t, gone, gone + 0.5)));
        var txt = "<small>fact(" + n + ")" + (k === 2 ? " · base case" : "") + "</small>";
        if (k === 2) txt += t >= 11 ? 'n == 1, so return <b style="color:var(--an-good)">1</b>' : "n = 1";
        else {
          var waiting = t >= T0[k] + 2,
            got = k === 1 ? t >= 15.5 : t >= 18.5;
          txt +=
            "n = " +
            n +
            (waiting ? " · " + n + " × fact(" + (n - 1) + ")" : "") +
            (got
              ? ' = <b style="color:var(--an-good)">' + (k === 1 ? "2 × 1 = 2" : "3 × 2 = 6") + "</b>"
              : waiting
                ? ' <span style="color:var(--muted)">… waiting</span>'
                : "");
        }
        fr.innerHTML = txt;
        fr.style.borderColor = k === 2 && t >= 11 && t < 14 ? "var(--an-good)" : "";
      });
      var a = prog(t, 14, 15.4);
      put(chips[0], lerp(600, 640, a), lerp(Y[2], Y[1], a), prog(t, 13.8, 14.1) * (1 - prog(t, 15.4, 15.6)));
      var b = prog(t, 17, 18.4);
      put(chips[1], lerp(640, 680, b), lerp(Y[1], Y[0], b), prog(t, 16.8, 17.1) * (1 - prog(t, 18.4, 18.6)));
      var c = prog(t, 20, 21.2);
      put(chips[2], lerp(680, 260, c), lerp(Y[0], 640, c), prog(t, 19.9, 20.2) * (1 - prog(t, 21.2, 21.4)));
      put(out, 40, 650, prog(t, 21.2, 21.6));
    };
  },
  tryit: {
    label: "Pick n (1 to 12) and see the chain of calls",
    value: "4",
    run: function (v) {
      v = v.trim();
      if (!/^\d{1,2}$/.test(v) || +v < 1 || +v > 12)
        return '<p class="an-err">Type a whole number from 1 to 12.</p>';
      var n = +v,
        rows = [],
        k,
        acc = 1;
      for (k = n; k >= 1; k--)
        rows.push(
          "<li><span>" +
            "&nbsp;".repeat(2 * (n - k)) +
            "fact(" +
            k +
            ")" +
            (k === 1 ? " = 1 (base case)" : " = " + k + " × fact(" + (k - 1) + ")") +
            "</span></li>",
        );
      for (k = 1; k <= n; k++) acc *= k;
      return (
        '<ol class="an-rows">' + rows.join("") + '</ol><p class="an-res">fact(' + n + ") = " + acc + "</p>"
      );
    },
  },
});

/* 7.2 a class is a blueprint; objects are built from it */
ANIM.def("7.2", {
  title: "A class is a blueprint; objects are built from it",
  dur: 28,
  chaps: [
    [0, "The class"],
    [3, 'Dog("Rex")'],
    [9, 'Dog("Fido")'],
    [15, "rex.speak()"],
  ],
  checks: [
    {
      t: 8.9,
      q: '<code>fido = Dog("Fido")</code> runs next. How many Dog objects will there be?',
      opts: ["Two, each with its own name", "One, shared by rex and fido"],
      a: 0,
      why: "Every call to Dog(...) builds a new object.",
    },
    {
      t: 17.4,
      q: "In <code>rex.speak()</code>, what is self inside speak?",
      opts: ["rex, the object before the dot", "The Dog class", "fido"],
      a: 0,
      why: "Python passes the object before the dot as self.",
    },
  ],
  caps: [
    [0, "A class is a blueprint; objects are the things built from it"],
    [1.5, "<code>class Dog</code> describes what every dog has and can do"],
    [3, '<code>Dog("Rex")</code> builds a new object and runs __init__ on it'],
    [5, "<code>self.name = name</code> stores the name on that object"],
    [9, '<code>Dog("Fido")</code> builds a second, separate object'],
    [15, "<code>rex.speak()</code> runs speak with self set to rex"],
    [18, 'So self.name is "Rex": Rex says woof'],
    [23, "One class, many objects, each with its own data"],
  ],
  build: function (stage, H) {
    var put = H.put,
      prog = H.prog;
    var code = anCode(
      H,
      [
        '<span class="k">class</span> Dog:',
        '    <span class="k">def</span> __init__(self, name):',
        "        self.name = name",
        '    <span class="k">def</span> speak(self):',
        '        <span class="k">return</span> self.name + " says woof"',
        'rex = Dog("Rex")',
        'fido = Dog("Fido")',
        "print(rex.speak())",
      ],
      40,
      16,
      21,
    );
    var bp = H.el(
      "an-room",
      '<small>class Dog · the blueprint</small><div class="an-vars"><div>__init__(self, name)</div><div>speak(self)</div></div>',
    );
    bp.style.borderStyle = "dashed";
    function obj() {
      var o = H.el("an-room", '<small>a Dog object</small><div class="an-vars"></div>');
      o.style.width = "300px";
      return o;
    }
    var o1 = obj(),
      o2 = obj(),
      v1 = o1.querySelector(".an-vars"),
      v2 = o2.querySelector(".an-vars");
    var t1 = H.el("an-name b", "rex"),
      t2 = H.el("an-name", "fido"),
      self = H.el("an-name b", "self");
    var out = H.el("an-out", "<span>Output</span>Rex says woof");
    return function (t) {
      put(code, 40, 16, 1);
      anHi(
        code,
        anSpan(t, [
          [1.5, 3],
          [3.6, 5],
          [5, 7],
          [99, 99],
          [16, 18],
          [3, 3.6],
          [9, 15],
          [18, 23],
        ]),
      );
      put(bp, 40, 360, prog(t, 1, 1.5));
      put(o1, 440, 350, prog(t, 4, 4.5));
      v1.innerHTML =
        t >= 5.5
          ? '<div><code>name</code> = <b>"Rex"</b></div>'
          : '<div style="color:var(--muted)">(empty)</div>';
      put(o2, 440, 534, prog(t, 10, 10.5));
      v2.innerHTML =
        t >= 11.5
          ? '<div><code>name</code> = <b>"Fido"</b></div>'
          : '<div style="color:var(--muted)">(empty)</div>';
      put(t1, 640, 300, prog(t, 6.5, 6.9));
      put(t2, 640, 488, prog(t, 12.5, 12.9));
      put(self, 450, 300, prog(t, 16, 16.4) * (1 - prog(t, 22, 22.4)));
      o1.style.boxShadow = t >= 16 && t < 22 ? "0 0 0 9px var(--blue-soft)" : "none";
      put(out, 40, 672, prog(t, 18, 18.5));
    };
  },
});
