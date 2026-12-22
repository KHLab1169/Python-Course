/* Each exercise's editor and feedback: Run and Submit (doRun), the console for programs that
   ask for input, style notes, the TA's review and Ask (doReview, doAsk), and refreshItem(), which
   redraws one lesson. Part of the app's shared scope: course.json sets the order. */
/* ================= editor + feedback in each exercise ================= */
var RUNOUT = {}; // eid -> {out, err, tests, ta, busy}
/* A failed test's detail lines. The grader's raw comparison ("Check failed: len(...) >= 2 (left
   side was 0, right side 2)") reads like code, so it goes behind a toggle; the rest, such as
   "Your output:", stays visible. */
function testDetail(d) {
  var raw = d.filter(function (l) {
      return l.indexOf("Check failed:") === 0;
    }),
    plain = d.filter(function (l) {
      return l.indexOf("Check failed:") !== 0;
    });
  return (
    (plain.length ? '<pre class="tdet">' + esc(plain.join("\n")) + "</pre>" : "") +
    (raw.length
      ? '<details class="tdet-raw"><summary>The check that failed</summary><pre class="tdet">' +
        esc(raw.join("\n")) +
        "</pre></details>"
      : "")
  );
}
function editorBlock(i, e) {
  var c = exerciseContent(i.id, e.id) || {},
    spec = GRADE[e.id],
    lang = c.lang || "python",
    isPy = lang === "python" || lang === "pycon";
  var canRun = isPy && !PY_RUNNER.failed;
  if (!canRun && !taAvailable()) return "";
  var r = RUNOUT[e.id] || {},
    val = editorCode(e.id) != null ? editorCode(e.id) : (spec && spec.starter) || "";
  var ph = isPy
    ? "Write your Python here. Ctrl+Enter runs it."
    : "Paste your work here (README, YAML, commands, written answer) for TA feedback.";
  var out =
    '<div class="ed" data-ed="' +
    e.id +
    '"><div class="ed-h"><span class="lbl">' +
    (isPy ? "Your code" : "Your work") +
    "</span>" +
    (spec
      ? spec.partial
        ? '<span class="tag peek" style="margin:0">basic checks</span>'
        : '<span class="tag ok" style="margin:0">autograded</span>'
      : "") +
    (PROGRESS.auto && PROGRESS.auto[e.id]
      ? '<span class="note">Tests: ' + PROGRESS.auto[e.id].p + "/" + PROGRESS.auto[e.id].t + "</span>"
      : "") +
    (PROGRESS.ta && PROGRESS.ta[e.id]
      ? '<span class="note">TA score: ' + PROGRESS.ta[e.id].score + "</span>"
      : "") +
    "</div>" +
    (lang === "pycon"
      ? '<p class="note" style="margin:0;padding:8px 12px;border-radius:6px;background:var(--warn-soft);color:var(--ink)"><b>Use print() here.</b> The hints and solution show the &gt;&gt;&gt; prompt, where Python displays every result for you. This box runs your code as a saved program, which only shows what you print, so write <code>print(1234 % 2)</code> instead of <code>1234 % 2</code>.</p>'
      : "") +
    '<textarea class="code-ed" id="ed-' +
    e.id +
    '" data-lang="' +
    lang +
    '" data-code="' +
    e.id +
    '" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="' +
    esc(ph) +
    '">' +
    esc(val) +
    "</textarea>";
  out +=
    '<div class="ed-act">' +
    (canRun
      ? '<button class="btn small" data-act="run" data-id="' +
        e.id +
        '" title="Try your code in the test console (Ctrl+Enter). Nothing is graded."' +
        (r.busy ? " disabled" : "") +
        ">Run</button>"
      : "") +
    (r.busy ? '<span class="note">' + esc(r.busy) + "</span>" : "") +
    (canRun && (!spec || spec.partial)
      ? '<span class="note">' +
        (spec
          ? "The basic checks only cover the start. Work through the checklist, then tick the exercise off or ask the TA."
          : "No automatic tests for this one: work through the checklist, then tick it off or ask the TA.") +
        "</span>"
      : "") +
    '<span class="sub">' +
    (taAvailable()
      ? '<button class="btn small" data-act="tareview" data-id="' +
        e.id +
        '"' +
        (r.taBusy ? " disabled" : "") +
        ">Ask the TA for feedback</button>"
      : "") +
    (canRun && spec
      ? '<button class="btn small primary" data-act="check" data-id="' +
        e.id +
        '" title="' +
        (spec.partial
          ? "Check the basics. This does not grade the whole task."
          : "Grade your answer against the tests") +
        '"' +
        (r.busy ? " disabled" : "") +
        ">" +
        (spec.partial ? "Run basic checks" : "Submit answer") +
        "</button>"
      : "") +
    "</span></div>";
  if (r.con) {
    var cn = r.con,
      body = consoleHtml(cn, e.id);
    out +=
      '<div class="console"><div class="console-h"><span>Test console' +
      (cn.waiting ? " &middot; waiting for your answer" : cn.done ? " &middot; finished" : "") +
      '</span><button data-act="conclear" data-id="' +
      e.id +
      '">Clear</button></div><pre>' +
      body +
      "</pre></div>";
  }
  if (r.tests) {
    var pass = r.tests.filter(function (x) {
      return x.ok;
    }).length;
    var allok = pass === r.tests.length && !(spec && spec.partial);
    out +=
      '<div class="tests' +
      (allok ? " allok" : "") +
      '"><p class="sublbl">Submission result</p>' +
      (allok
        ? '<div class="win"><span class="winmark" aria-hidden="true"></span><div><b>' +
          (pass === 1 ? "Test passed" : "All " + pass + " tests passed") +
          '</b><span>Exercise complete. Your answer is saved.</span></div><button class="btn small" data-act="nextex" data-id="' +
          e.id +
          '">' +
          (nextExId(e.id) ? "Next exercise" : "Finish the lesson") +
          "</button></div>"
        : "<p><b>" +
          pass +
          " of " +
          r.tests.length +
          (spec && spec.partial ? " basic checks passed" : " tests passed") +
          "</b>" +
          (spec && spec.partial && pass === r.tests.length ? " Now finish the checklist." : "") +
          "</p>") +
      "<ul>" +
      r.tests
        .map(function (x) {
          return (
            '<li class="' +
            (x.ok ? "ok" : "no") +
            '"><span>' +
            (x.ok ? "✓" : "✗") +
            "</span><div><b>" +
            esc(x.name) +
            "</b>" +
            (x.ok
              ? ""
              : "<pre>" + esc(x.msg) + "</pre>" + (x.detail && x.detail.length ? testDetail(x.detail) : "")) +
            "</div></li>"
          );
        })
        .join("") +
      "</ul>" +
      styleBlock(r) +
      "</div>";
  } else if (r.err && !(r.con && r.con.err === r.err)) {
    // A submission that couldn't be graded: stopped after the time limit, or the grader failed.
    out +=
      '<div class="tests"><p class="sublbl">Submission result</p><pre class="tdet">' +
      esc(r.err) +
      "</pre></div>";
  }
  out += hintOffer(e);
  if (r.ta) {
    var t = r.ta,
      rb = t.rubric || {};
    out +=
      '<div class="tafb"><div class="ta-h"><b>TA feedback</b><span class="ta-score">' +
      esc(String(t.score)) +
      "/100</span></div>" +
      '<div class="rub">' +
      ["correctness", "readability", "robustness", "idiomatic"]
        .map(function (k) {
          return "<span>" + k + " <b>" + (rb[k] != null ? rb[k] : "-") + "/5</b></span>";
        })
        .join("") +
      "</div>" +
      (t.summary ? "<p>" + esc(t.summary) + "</p>" : "") +
      (t.strengths && t.strengths.length
        ? '<p class="lbl">Strengths</p><ul>' +
          t.strengths
            .map(function (s) {
              return "<li>" + esc(s) + "</li>";
            })
            .join("") +
          "</ul>"
        : "") +
      (t.improvements && t.improvements.length
        ? '<p class="lbl">To improve</p><ul>' +
          t.improvements
            .map(function (s) {
              return "<li>" + esc(s) + "</li>";
            })
            .join("") +
          "</ul>"
        : "") +
      (t.next_step ? "<p><b>Next step:</b> " + esc(t.next_step) + "</p>" : "") +
      "</div>";
  } else if (r.taBusy)
    out += '<p class="note">The TA is reading your work. This can take up to a minute.</p>';
  else if (r.taErr) out += '<p class="note">' + esc(r.taErr) + "</p>";
  return out + "</div>";
}
function promptHtml(p) {
  if (p.indexOf("\n") < 0) return '<p class="p">' + esc(p) + "</p>";
  return (
    '<div class="p spec">' +
    p
      .split(/\n\n+/)
      .map(function (b) {
        var ls = b.split("\n"),
          head = "";
        if (/^[A-Z][^:]{2,60}:$/.test(ls[0])) {
          head = '<p class="spech">' + esc(ls[0].slice(0, -1)) + "</p>";
          ls = ls.slice(1);
        }
        if (
          ls.length &&
          ls.every(function (l) {
            return /^- /.test(l);
          })
        )
          return (
            head +
            "<ul>" +
            ls
              .map(function (l) {
                return "<li>" + inlineMarkdown(l.slice(2)) + "</li>";
              })
              .join("") +
            "</ul>"
          );
        var m = /^([A-Z][A-Za-z ]{2,40}): (.*)$/.exec(ls.join(" "));
        if (m && !head) return "<p><b>" + esc(m[1]) + ":</b> " + inlineMarkdown(m[2]) + "</p>";
        return head + (ls.length ? "<p>" + inlineMarkdown(ls.join(" ")) + "</p>" : "");
      })
      .join("") +
    "</div>"
  );
}
function styleBlock(r) {
  if (!r.style) return "";
  if (!r.style.length)
    return '<div class="stylen ok"><p class="sublbl">Style notes (not graded)</p><p class="note">No style notes. Clean, readable code.</p></div>';
  return (
    '<div class="stylen"><p class="sublbl">Style notes (not graded)</p><ul>' +
    r.style
      .map(function (n) {
        return '<li><span class="ln">line ' + n.line + "</span>" + esc(n.msg) + "</li>";
      })
      .join("") +
    '</ul><p class="note">These follow PEP 8 and common Python habits. They never change your grade; fix them when it helps readability.</p></div>'
  );
}
function askBlock(i) {
  if (!taAvailable()) return stuckBlock(i);
  var ch = taChats[i.id] || { turns: [] };
  var msgs =
    ch.turns
      .map(function (t) {
        return (
          '<div class="msg ' +
          t.role +
          '">' +
          (t.role === "user" ? "<b>You</b>" : "<b>TA</b>") +
          '<div class="mt">' +
          esc(t.content) +
          "</div></div>"
        );
      })
      .join("") +
    (ch.busy
      ? '<div class="msg assistant"><b>TA</b><div class="mt" id="ta-live-' +
        i.id +
        '">' +
        esc(ch.live || "Thinking...") +
        "</div></div>"
      : "") +
    (ch.err ? '<p class="note">' + esc(ch.err) + "</p>" : "");
  return (
    '<section class="ask"><h4 class="lbl" style="margin:0">Ask the TA about this lesson' +
    (typeof TA_LOCAL !== "undefined" && TA_LOCAL
      ? ' <span class="note">(answered by ' + esc(TA_LOCAL) + " on this computer)</span>"
      : "") +
    "</h4>" +
    (msgs ? '<div class="msgs">' + msgs + "</div>" : "") +
    '<div class="askrow"><textarea id="ask-' +
    i.id +
    '" data-ask="' +
    i.id +
    '" placeholder="For example: why does input() give me text instead of a number?"></textarea>' +
    (ch.busy
      ? '<button class="btn small" data-act="askstop" data-id="' + i.id + '">Stop</button>'
      : '<button class="btn small primary" data-act="ask" data-id="' + i.id + '">Ask</button>') +
    "</div></section>"
  );
}
function refreshItem(lid) {
  var body = document.querySelector('[data-body="' + lid + '"]');
  var it = ITEMS.find(function (i) {
    return i.id === lid;
  });
  if (body && it) {
    var y = window.scrollY,
      focusId = document.activeElement && document.activeElement.id;
    body.innerHTML = itemBody(it);
    highlight(body.closest("details") || body);
    window.scrollTo(0, y);
    if (focusId) {
      var f = document.getElementById(focusId);
      if (f) f.focus();
    }
    var m = TRACK1_MODULES.find(function (x) {
      return x.items.indexOf(it) >= 0;
    });
    var ps = m && document.querySelector('details.mod[data-mod="' + m.id + '"] .mpts');
    if (ps) {
      var mp = modPoints(m);
      ps.textContent = mp.got + "/" + mp.tot + " pts";
    }
  } else render();
}
function consoleHtml(cn, eid) {
  // cn.out holds prompts, echoed answers and printed output; answers are highlighted
  var txt = cn.out || "",
    h = "",
    pos = 0;
  (cn.answers || []).forEach(function (a) {
    var needle = a + "\n",
      i = txt.indexOf(needle, pos);
    if (i < 0) return;
    h += esc(txt.slice(pos, i)) + '<span class="ans">' + esc(a) + "</span>\n";
    pos = i + needle.length;
  });
  h += esc(txt.slice(pos));
  if (cn.waiting)
    h +=
      '<input class="con-in" data-conin="' +
      eid +
      '" aria-label="Your answer" autocomplete="off" spellcheck="false" placeholder="type, then Enter">';
  else if (cn.err)
    h += (txt && !/\n$/.test(txt) ? "\n" : "") + '<span class="err">' + esc(cn.err) + "</span>";
  else if (cn.done && !txt) h += '<span class="dim">(no output: use print() to show results)</span>';
  return h;
}
async function consoleRun(eid, code) {
  var r = RUNOUT[eid],
    cn = r.con;
  var stdin = cn.answers.length ? cn.answers.join("\n") + "\n" : "";
  var rr = await pyCall({ type: "run", code: code, stdin: stdin }, 10000);
  cn.waiting = false;
  cn.done = false;
  cn.err = "";
  if (rr.timeout) {
    cn.out = "";
    cn.err = "Stopped after 10 seconds. Check for an infinite loop.";
    cn.done = true;
    return;
  }
  if (rr.error) {
    cn.err = rr.error;
    cn.done = true;
    return;
  }
  var o = JSON.parse(rr.result);
  cn.out = o.out || "";
  if (o.err && o.err.indexOf("EOFError: The program asked for more input") >= 0) {
    cn.waiting = true;
    return;
  }
  cn.err = o.err || "";
  cn.done = true;
}
async function answerConsole(eid, value) {
  var info = exInfo(eid),
    r = RUNOUT[eid];
  if (!info || !r || !r.con || !r.con.waiting) return;
  r.con.answers.push(value);
  r.busy = "Running...";
  refreshItem(info.it.id);
  var ta = document.getElementById("ed-" + eid);
  try {
    await consoleRun(eid, ta ? ta.value : editorCode(eid) || "");
  } catch (e) {
    r.con.err = "Python couldn't start in this view.";
    r.con.waiting = false;
  }
  r.busy = "";
  refreshItem(info.it.id);
  focusConsole(eid);
}
function focusConsole(eid) {
  var el = document.querySelector('[data-conin="' + eid + '"]');
  if (el) el.focus({ preventScroll: false });
}
async function doRun(eid, mode) {
  var info = exInfo(eid);
  if (!info) return;
  var ta = document.getElementById("ed-" + eid),
    code = ta ? ta.value : editorCode(eid) || "";
  var r = (RUNOUT[eid] = RUNOUT[eid] || {});
  var practising = practiceMode(eid);
  editorSave(eid, code);
  var working = mode === "check" ? "Checking..." : "Running...";
  // PY.status is set once Python has loaded in this page, so a restart after a time-out isn't a download.
  r.busy = PY_RUNNER.loaded
    ? working
    : PY_RUNNER.status
      ? "Starting Python again..."
      : "Loading Python (first time only, about 14 MB)...";
  if (mode === "check") {
    r.tests = null;
    r.err = "";
  }
  refreshItem(info.it.id);
  if (!PY_RUNNER.loaded)
    pyStart().then(
      function () {
        if (r.busy && r.busy !== working) {
          r.busy = working;
          refreshItem(info.it.id);
        }
      },
      function () {},
    );
  try {
    if (mode === "check") {
      var spec = GRADE[eid];
      var res = await pyCall(
        { type: "grade", code: code, spec: JSON.stringify({ main: !!spec.main, cases: spec.cases }) },
        20000,
      );
      r.busy = "";
      if (res.timeout) {
        r.tests = null;
        r.out = "";
        r.err = "Stopped after 20 seconds. Check for an infinite loop or an input() the tests didn't expect.";
      } else if (res.error) {
        r.err = res.error;
      } else {
        r.tests = JSON.parse(res.result);
        r.out = null;
        r.err = "";
        r.style = null;
        pyCall({ type: "style", code: code }, 8000).then(function (st) {
          try {
            r.style = st && st.result ? JSON.parse(st.result) : [];
          } catch (e) {
            r.style = [];
          }
          refreshItem(info.it.id);
        });
        var pass = r.tests.filter(function (x) {
          return x.ok;
        }).length;
        if (!practising || practising === "interview") logAttempt(eid, r.tests);
        if (practising === "bug" || practising === "tests") {
          practiceSubmitted(eid, practising, pass === r.tests.length);
        } else if (spec.partial) {
          toast(
            pass === r.tests.length
              ? "Basic checks passed. Finish with the checklist."
              : pass + " of " + r.tests.length + " basic checks passed.",
          );
          save();
        } else {
          PROGRESS.auto = PROGRESS.auto || {};
          var prev = PROGRESS.auto[eid];
          PROGRESS.auto[eid] = { p: Math.max(pass, prev ? prev.p : 0), t: r.tests.length, at: today() };
          if (pass === r.tests.length) {
            // A first solution in an interview is the learner's answer from now on.
            if (practising === "interview" && (!PROGRESS.ex[eid] || REVIEW[eid])) codeSave(eid, code);
            if (!PROGRESS.ex[eid]) {
              PROGRESS.ex[eid] = today();
              countActivity(1);
            }
            toast("All tests passed. Exercise ticked off.");
            xrPassed(eid);
            if (REVIEW[eid])
              setTimeout(function () {
                finishReview(eid);
              }, 50);
          }
          save();
        }
      }
    } else {
      r.con = { answers: [], out: "", waiting: false, done: false, err: "" };
      await consoleRun(eid, code);
      r.busy = "";
    }
  } catch (e) {
    r.busy = "";
    r.err = "Python couldn't start in this view. You can still copy the code into your own editor.";
    if (r.con) {
      r.con.err = r.err;
      r.con.waiting = false;
      r.con.done = true;
    }
    PY_RUNNER.failed = true;
  }
  refreshItem(info.it.id);
  if (r.con && r.con.waiting) focusConsole(eid);
}
document.addEventListener("keydown", function (e) {
  var el = e.target;
  if (!el || !el.dataset || !el.dataset.conin || e.key !== "Enter") return;
  e.preventDefault();
  answerConsole(el.dataset.conin, el.value);
});
async function doReview(eid) {
  var info = exInfo(eid);
  if (!info || !SAMPLE) return;
  var ta = document.getElementById("ed-" + eid),
    code = (ta ? ta.value : editorCode(eid) || "").trim();
  if (!code) {
    toast("Write or paste your answer first.");
    return;
  }
  editorSave(eid, code);
  var r = (RUNOUT[eid] = RUNOUT[eid] || {});
  var tests = r.tests
    ? r.tests.filter(function (x) {
        return x.ok;
      }).length +
      " of " +
      r.tests.length +
      " tests passed" +
      (r.tests.some(function (x) {
        return !x.ok;
      })
        ? " (failed: " +
          r.tests
            .filter(function (x) {
              return !x.ok;
            })
            .map(function (x) {
              return x.name;
            })
            .join(", ") +
          ")"
        : "")
    : "";
  r.taBusy = true;
  r.ta = null;
  r.taErr = "";
  refreshItem(info.it.id);
  try {
    var j = await SAMPLE.json(taReviewPrompt(info, code, tests), { modelTier: "default" });
    var sc = Math.max(0, Math.min(100, Math.round(Number(j && j.score) || 0)));
    j.score = sc;
    r.ta = j;
    PROGRESS.ta = PROGRESS.ta || {};
    var prev = PROGRESS.ta[eid];
    PROGRESS.ta[eid] = { score: Math.max(sc, prev ? prev.score : 0), last: sc, at: today() };
    save();
  } catch (e) {
    r.taErr = taErr(e);
  }
  r.taBusy = false;
  refreshItem(info.it.id);
}
async function doAsk(lid) {
  var it = ITEMS.find(function (i) {
    return i.id === lid;
  });
  if (!it || !SAMPLE) return;
  var box = document.getElementById("ask-" + lid),
    q = box ? box.value.trim() : "";
  if (!q) return;
  var ch = (taChats[lid] = taChats[lid] || { turns: [] });
  ch.turns.push({ role: "user", content: q });
  ch.busy = true;
  ch.live = "";
  ch.err = "";
  ch.ctl = new AbortController();
  refreshItem(lid);
  try {
    var hist = ch.turns.slice(-10);
    var res = await SAMPLE(taAskPrompt(it, hist), {
      cache: false,
      signal: ch.ctl.signal,
      modelTier: "default",
      onText: function (u) {
        ch.live = u.text;
        var el = document.getElementById("ta-live-" + lid);
        if (el) el.textContent = u.text;
      },
    });
    ch.turns.push({ role: "assistant", content: res.text });
  } catch (e) {
    if (e && e.text) ch.turns.push({ role: "assistant", content: e.text });
    ch.err = taErr(e);
  }
  ch.busy = false;
  ch.live = "";
  refreshItem(lid);
}
