/* Python course: richer animations for the hardest Track 2 topics (replace their card versions). */
(function () {
  var K = function (s) {
    return '<span class="k">' + s + "</span>";
  };
  var C = function (s) {
    return "<code>" + s + "</code>";
  };
  var S = ANIM.story;

  S("A6.3", {
    title: "A decorator wraps a function in another one",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["@timed", K("def") + " work(n): …", Cm0("# is the same as:"), "work = timed(work)"],
        size: 25,
      },
      orig: { k: "box", x: 500, y: 300, w: 260, html: "<small>original</small>work" },
      wrap: { k: "box", x: 200, y: 300, w: 240, html: "<small>wrapper</small>calls →" },
      t0: { k: "chip", x: 60, y: 440, html: "1 start timer" },
      t1: { k: "chip", x: 60, y: 500, html: "2 call original work(n)" },
      t2: { k: "chip", x: 60, y: 560, html: "3 print time" },
      a1: { k: "arrow", x: 440, y: 340, x2: 495, y2: 340 },
      a2: { k: "arrow", x: 0, y: 0, x2: 0, y2: 0 },
      nm: { k: "name", x: 60, y: 250, html: "work" },
      ar: { k: "arrow", x: 150, y: 270, x2: 495, y2: 320 },
      wr: {
        k: "text",
        x: 60,
        y: 640,
        w: 700,
        html: C("@functools.wraps(func)") + " copies the name and docstring onto the wrapper",
      },
    },
    steps: [
      {
        ch: "The function",
        c: "The name <code>work</code> points at the original function",
        s: { code: { o: 1, hi: 1 }, orig: { o: 1 }, nm: { o: 1 }, ar: { o: 1 } },
      },
      {
        ch: "Wrapping",
        c: "<code>timed(work)</code> builds a new function around it",
        s: { code: { hi: 3 }, wrap: { o: 1 }, a1: { o: 1 } },
      },
      {
        c: "…and the name now points at the wrapper",
        q: [
          "After decorating, what does calling <code>work(5)</code> run first?",
          ["The wrapper", "The original work", "timed"],
          0,
          "The name was rebound to the wrapper, which then calls the original.",
        ],
        s: { ar: { x2: 195, y2: 320 }, nm: { cls: "b" } },
      },
      {
        ch: "A call",
        c: "Each call runs the wrapper's code around the original",
        s: { t0: { o: 1 }, t1: { o: 1 }, t2: { o: 1 } },
      },
      {
        ch: "wraps",
        c: "Without <code>wraps</code>, work.__name__ would say 'wrapper'",
        s: { wr: { o: 1 } },
      },
    ],
  });

  S("A9.2", {
    title: "The GIL: one thread runs Python at a time",
    actors: {
      gil: { k: "box", x: 330, y: 40, w: 140, html: "<small>the GIL</small>🔑" },
      t1: { k: "box", x: 40, y: 220, w: 220, html: "<small>thread 1</small>Python code" },
      t2: { k: "box", x: 290, y: 220, w: 220, html: "<small>thread 2</small>waiting", cls: "dim" },
      t3: { k: "box", x: 540, y: 220, w: 220, html: "<small>thread 3</small>waiting", cls: "dim" },
      key: { k: "chip", x: 110, y: 160, html: "🔑" },
      cpu: {
        k: "text",
        x: 40,
        y: 400,
        w: 720,
        html: "CPU work: threads take turns, so 3 threads ≈ the speed of 1",
      },
      io: {
        k: "text",
        x: 40,
        y: 400,
        w: 720,
        html: "Waiting for the network releases the key: other threads run meanwhile",
      },
      rule: { k: "card", x: 40, y: 540, html: "I/O-bound: threads help. CPU-bound: use processes." },
    },
    steps: [
      {
        c: "Only the thread holding the GIL may run Python bytecode",
        s: { gil: { o: 1 }, t1: { o: 1 }, t2: { o: 1 }, t3: { o: 1 }, key: { o: 1 } },
      },
      { ch: "CPU-bound", c: "Thread 1 computes; the others wait for the key", s: { cpu: { o: 1 } } },
      {
        c: "The key passes around, but only one runs at a time",
        s: {
          key: { x: 360 },
          t1: { cls: "dim", html: "<small>thread 1</small>waiting" },
          t2: { cls: "", html: "<small>thread 2</small>Python code" },
        },
      },
      {
        ch: "I/O-bound",
        c: "A thread waiting for the network gives the key back",
        q: [
          "Three threads each wait 1 s for a web page. Roughly how long in total?",
          ["About 1 s", "About 3 s", "About 0.3 s"],
          0,
          "Waiting releases the GIL, so the waits overlap.",
        ],
        s: {
          cpu: { o: 0 },
          io: { o: 1 },
          t1: { cls: "", html: "<small>thread 1</small>waiting for network" },
          t3: { cls: "", html: "<small>thread 3</small>waiting for network" },
        },
      },
      { c: "So the rule of thumb", s: { rule: { o: 1 } } },
    ],
  });

  S("A9.4", {
    title: "asyncio: one thread, many waits",
    actors: {
      loop: { k: "box", x: 300, y: 40, w: 200, html: "<small>event loop</small>runs one task" },
      a: { k: "box", x: 40, y: 230, w: 220, html: "<small>fetch('a')</small>running" },
      b: { k: "box", x: 290, y: 230, w: 220, html: "<small>fetch('b')</small>ready", cls: "dim" },
      c: { k: "box", x: 540, y: 230, w: 220, html: "<small>fetch('c')</small>ready", cls: "dim" },
      clock: { k: "text", x: 40, y: 400, html: "time: 0.0 s" },
      n: {
        k: "text",
        x: 40,
        y: 480,
        w: 720,
        html: C("await") + " is where a task says: I'm waiting, run someone else",
      },
      res: { k: "card", x: 40, y: 590, html: "All three finish after about 1 s, not 3 s." },
    },
    steps: [
      {
        c: "<code>gather</code> schedules three coroutines on one event loop",
        s: { loop: { o: 1 }, a: { o: 1 }, b: { o: 1 }, c: { o: 1 }, clock: { o: 1 } },
      },
      {
        ch: "await",
        c: "Task a reaches <code>await</code> (a 1 s network wait) and pauses",
        s: {
          a: { html: "<small>fetch('a')</small>waiting…", cls: "dim" },
          b: { html: "<small>fetch('b')</small>running", cls: "" },
          n: { o: 1 },
        },
      },
      {
        c: "The loop runs b until it waits too, then c",
        s: {
          b: { html: "<small>fetch('b')</small>waiting…", cls: "dim" },
          c: { html: "<small>fetch('c')</small>waiting…", cls: "dim" },
          clock: { html: "time: 0.01 s" },
        },
      },
      {
        ch: "Resume",
        c: "As each wait ends, the loop resumes that task",
        q: [
          "Is anything running in parallel on several cores here?",
          ["No: one thread, the waits overlap", "Yes, three cores", "Yes, three threads"],
          0,
          "asyncio is concurrency on one thread, not parallelism.",
        ],
        s: {
          a: { html: "<small>fetch('a')</small>done", cls: "lo" },
          b: { html: "<small>fetch('b')</small>done", cls: "lo" },
          c: { html: "<small>fetch('c')</small>done", cls: "lo" },
          clock: { html: "time: 1.0 s" },
        },
      },
      { c: "That's the whole trick", s: { res: { o: 1 } } },
    ],
  });

  S("A6.6", {
    title: "Names are labels on objects",
    actors: {
      code: { k: "code", x: 40, y: 30, lines: ["a = [1, 2]", "b = a", "b.append(3)", "b = [9]"], size: 26 },
      at: { k: "name", x: 80, y: 300, html: "a" },
      bt: { k: "name", x: 80, y: 420, html: "b", cls: "b" },
      l1: { k: "row", x: 330, y: 340, cells: ["1", "2"] },
      l2: { k: "row", x: 330, y: 500, cells: ["9"] },
      aa: { k: "arrow", x: 120, y: 320, x2: 322, y2: 365 },
      ab: { k: "arrow", x: 120, y: 440, x2: 322, y2: 385 },
      is: { k: "text", x: 40, y: 630, w: 720, html: C("a is b") + " → True: one object, two names" },
    },
    steps: [
      {
        c: "<code>a</code> labels a list",
        s: { code: { o: 1, hi: 0 }, at: { o: 1 }, l1: { o: 1 }, aa: { o: 1 } },
      },
      {
        ch: "Assignment",
        c: "<code>b = a</code> adds a second label to the <b>same</b> list: nothing is copied",
        s: { code: { hi: 1 }, bt: { o: 1 }, ab: { o: 1 }, is: { o: 1 } },
      },
      {
        ch: "Mutation",
        c: "Changing the list through b is visible through a",
        q: [
          "After <code>b.append(3)</code>, what is <code>a</code>?",
          ["[1, 2, 3]", "[1, 2]", "[3]"],
          0,
          "Both names label one list.",
        ],
        s: { code: { hi: 2 }, l1: { cells: ["1", "2", "3"], hot: 2 } },
      },
      {
        ch: "Rebinding",
        c: "<code>b = [9]</code> moves only the label b",
        s: {
          code: { hi: 3 },
          l2: { o: 1 },
          ab: { y2: 525 },
          is: { html: C("a is b") + " → False now; a is still [1, 2, 3]" },
        },
      },
    ],
  });

  function Cm0(s) {
    return '<span class="c">' + s + "</span>";
  }
})();
