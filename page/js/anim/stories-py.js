/* Python course: story animations for the lessons without a hand-drawn one (see story.js). */
(function () {
  var K = function (s) {
    return '<span class="k">' + s + "</span>";
  };
  var Cm = function (s) {
    return '<span class="c">' + s + "</span>";
  };
  var L = function (s) {
    return '<span class="lo">' + s + "</span>";
  };
  var C = function (s) {
    return "<code>" + s + "</code>";
  };
  var S = ANIM.story;

  S("1.1", {
    title: "The prompt shows values; a program shows only what it prints",
    actors: {
      hd1: {
        k: "hd",
        x: 40,
        y: 30,
        html: "The interactive prompt<small>type an expression, see its value</small>",
      },
      p1: { k: "text", x: 60, y: 160, html: C(">>> 2 + 3") },
      r1: { k: "text", x: 60, y: 210, html: C("5"), cls: "an-b" },
      p2: { k: "text", x: 60, y: 280, html: C(">>> print('hi', 'there')") },
      r2: { k: "text", x: 60, y: 330, html: C("hi there") },
      gap: { k: "lbl", x: 330, y: 340, html: "one space between" },
      hd2: { k: "hd", x: 40, y: 30, html: "The same lines in a file<small>run from top to bottom</small>" },
      file: { k: "code", x: 40, y: 150, lines: ["2 + 3", "print(2 + 3)"] },
      out: { k: "out", x: 60, y: 330, html: "" },
      note: {
        k: "card",
        x: 40,
        y: 430,
        html: "Line 1 is worked out, then thrown away. Only <code>print</code> shows anything.",
      },
      err: {
        k: "err",
        x: 40,
        y: 150,
        html: 'Traceback (most recent call last):<br>&nbsp;&nbsp;File "hello.py", line 1<br>&nbsp;&nbsp;&nbsp;&nbsp;print("hi" + 5)<br><b>TypeError: can only concatenate str (not "int") to str</b>',
      },
      up: { k: "arrow", x: 740, y: 360, x2: 740, y2: 290, cls: "lo" },
      hint: {
        k: "text",
        x: 40,
        y: 380,
        w: 720,
        html: "Read an error from the <b>bottom</b>: the last line names the problem.",
      },
    },
    steps: [
      {
        ch: "The prompt",
        c: "At the <code>&gt;&gt;&gt;</code> prompt you type an expression…",
        s: { hd1: { o: 1 }, p1: { o: 1 } },
      },
      { c: "…and the interpreter shows its value straight away", d: 3, s: { r1: { o: 1 } } },
      {
        c: "<code>print</code> shows several values, separated by commas in the call",
        q: [
          "What does <code>print('hi', 'there')</code> show?",
          ["hi there", "hithere", "'hi', 'there'"],
          0,
          "print puts one space between the values it is given.",
        ],
        s: { p2: { o: 1 }, r2: { o: 1 }, gap: { o: 1 } },
      },
      {
        ch: "A file",
        c: "Put the same two lines in a file and run it",
        s: {
          hd1: { o: 0 },
          p1: { o: 0 },
          r1: { o: 0 },
          p2: { o: 0 },
          r2: { o: 0 },
          gap: { o: 0 },
          hd2: { o: 1 },
          file: { o: 1 },
          out: { o: 1 },
        },
      },
      {
        c: "Line 1: Python works out 2 + 3… and nothing appears",
        q: [
          "The file runs <code>2 + 3</code> on its own line. What appears?",
          ["Nothing", "5", "2 + 3"],
          0,
          "A program only shows what it prints. The value 5 is worked out and dropped.",
        ],
        s: { file: { hi: 0 } },
      },
      { c: "Line 2: <code>print</code> sends 5 to the output", s: { file: { hi: 1 }, out: { html: "5" } } },
      {
        c: "That is the difference: the prompt echoes values, a program only shows what it prints",
        s: { note: { o: 1 } },
      },
      {
        ch: "Errors",
        c: "When something goes wrong, Python prints a traceback",
        s: { hd2: { o: 0 }, file: { o: 0 }, out: { o: 0 }, note: { o: 0 }, err: { o: 1 } },
      },
      {
        c: "Start at the bottom: the last line says what kind of error it is, and why",
        d: 5,
        s: { up: { o: 1 }, hint: { o: 1 } },
      },
    ],
  });

  S("1.4", {
    title: "Calling a function, and importing one",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "abs(-7)",
          K("import") + " math",
          "math.sqrt(16)",
          K("from") + " math " + K("import") + " floor",
          "floor(3.7)",
        ],
      },
      m: { k: "box", x: 80, y: 330, w: 260, html: "<small>machine</small>abs" },
      inp: { k: "chip", x: 400, y: 345, html: "-7" },
      res: { k: "chip", x: 400, y: 345, html: "7", cls: "lo" },
      built: { k: "lbl", x: 80, y: 290, html: "built-in: always there" },
      shelf: {
        k: "box",
        x: 80,
        y: 330,
        w: 640,
        html: "<small>module math (loaded by import)</small>sqrt &nbsp; floor &nbsp; pi &nbsp; ceil &nbsp; …",
      },
      pre: {
        k: "text",
        x: 80,
        y: 480,
        w: 480,
        size: 28,
        html: C("math.sqrt") + " : the module name, a dot, the function",
      },
      r2: { k: "chip", x: 600, y: 470, html: "4.0", cls: "lo" },
      copy: { k: "box", x: 80, y: 560, html: "floor" },
      r3: { k: "chip", x: 300, y: 560, html: "3", cls: "lo" },
    },
    steps: [
      {
        ch: "Calling",
        c: "A function is a machine: brackets after its name run it",
        s: { code: { o: 1, hi: 0 }, m: { o: 1 }, built: { o: 1 } },
      },
      { c: "The argument goes in…", d: 3, s: { inp: { o: 1, x: 120, y: 410 } } },
      {
        c: "…and a value comes back. <code>abs(-7)</code> returns 7",
        q: [
          "What does <code>abs(-7)</code> give back?",
          ["7", "-7", "Nothing, it prints"],
          0,
          "abs returns the distance from zero, as a value you can store or print.",
        ],
        s: { inp: { o: 0 }, res: { o: 1, x: 400, y: 345 } },
      },
      {
        ch: "import",
        c: "Other functions live in modules. <code>import math</code> loads the module",
        s: { m: { o: 0 }, res: { o: 0 }, built: { o: 0 }, code: { hi: 1 }, shelf: { o: 1 } },
      },
      {
        c: "Reach inside with a dot: <code>math.sqrt(16)</code> is 4.0",
        s: { code: { hi: 2 }, pre: { o: 1 }, r2: { o: 1 } },
      },
      {
        ch: "from … import",
        c: "<code>from math import floor</code> copies one name into your file",
        q: [
          "After <code>from math import floor</code>, how do you call it?",
          ["floor(3.7)", "math.floor(3.7) only", "import.floor(3.7)"],
          0,
          "from … import puts the name itself in your file, so no math. prefix is needed.",
        ],
        s: { code: { hi: 3 }, copy: { o: 1 } },
      },
      {
        c: "Now <code>floor(3.7)</code> works without the prefix and gives 3",
        s: { code: { hi: 4 }, r3: { o: 1 } },
      },
    ],
  });

  S("1.5", {
    title: "A program runs from top to bottom",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          Cm("# greet.py: say hello twice"),
          "name = " + L("'Ada'"),
          "print('Hello,', name)",
          "name * 2" + Cm("  # worked out, not shown"),
          "print('Bye,', name)",
        ],
      },
      arrow: { k: "arrow", x: 10, y: 70, x2: 36, y2: 70 },
      tag: { k: "name", x: 120, y: 340, html: "name" },
      v: { k: "val", x: 250, y: 320, html: "'Ada'", w: 170 },
      out: { k: "out", x: 60, y: 470, html: "" },
      skip: { k: "lbl", x: 520, y: 290, html: "comment: skipped" },
      end: { k: "card", x: 40, y: 580, html: "Only <code>print</code> lines put anything on the screen." },
    },
    steps: [
      {
        ch: "Line by line",
        c: "Python reads the file from the first line to the last",
        s: { code: { o: 1 }, arrow: { o: 1 }, out: { o: 1 } },
      },
      {
        c: "A line starting with <code>#</code> is a comment: notes for people, ignored by Python",
        s: { code: { hi: 0 }, skip: { o: 1 } },
      },
      {
        c: "<code>name = 'Ada'</code> labels a value",
        s: { code: { hi: 1 }, arrow: { y: 110, y2: 110 }, skip: { o: 0 }, tag: { o: 1 }, v: { o: 1 } },
      },
      {
        c: "<code>print</code> writes a line to the output",
        s: { code: { hi: 2 }, arrow: { y: 150, y2: 150 }, out: { html: "Hello, Ada" } },
      },
      {
        c: "An expression on its own is worked out, then forgotten",
        q: [
          "Line 4 is <code>name * 2</code>. What appears?",
          ["Nothing", "AdaAda", "An error"],
          0,
          "In a saved program, a value that isn't printed is simply dropped.",
        ],
        s: { code: { hi: 3 }, arrow: { y: 190, y2: 190 } },
      },
      {
        c: "The last print adds a second line, and the program ends",
        s: {
          code: { hi: 4 },
          arrow: { y: 230, y2: 230 },
          out: { html: "Hello, Ada<br>Bye, Ada" },
          end: { o: 1 },
        },
      },
    ],
  });

  S("1.6", {
    title: "Quotes, escapes, + and *",
    actors: {
      q1: { k: "text", x: 40, y: 40, html: C("'It\\'s'") + " &nbsp;and&nbsp; " + C('"It\'s"') },
      same: { k: "val", x: 520, y: 26, html: "It's", w: 200, h: 80 },
      eq: { k: "lbl", x: 40, y: 100, html: "same string: pick the quotes that avoid a backslash" },
      e1: { k: "text", x: 40, y: 170, html: C("'one\\ntwo'") },
      o1: { k: "out", x: 420, y: 160, html: "one<br>two" },
      nl: { k: "lbl", x: 40, y: 220, html: "\\n is one character: a new line" },
      j: { k: "text", x: 40, y: 320, html: C("'ab' + 'cd'") },
      jr: { k: "val", x: 420, y: 300, html: "'abcd'", w: 200, h: 80 },
      m: { k: "text", x: 40, y: 420, html: C("'ha' * 3") },
      mr: { k: "val", x: 420, y: 400, html: "'hahaha'", w: 220, h: 80 },
      bad: { k: "text", x: 40, y: 520, html: C("'Age: ' + 7") },
      st: { k: "stamp", x: 420, y: 520, html: "TypeError" },
      fix: { k: "text", x: 40, y: 600, html: C("'Age: ' + str(7)") + " &nbsp;→&nbsp; " + C("'Age: 7'") },
    },
    steps: [
      {
        ch: "Quotes",
        c: "Single and double quotes make exactly the same kind of string",
        s: { q1: { o: 1 }, same: { o: 1 }, eq: { o: 1 } },
      },
      {
        ch: "Escapes",
        c: "A backslash starts an escape: <code>\\n</code> means new line",
        q: [
          "How many lines does <code>print('one\\ntwo')</code> show?",
          ["2", "1", "3"],
          0,
          "\\n is a single new-line character, so the text breaks after one.",
        ],
        s: { e1: { o: 1 }, nl: { o: 1 } },
      },
      { c: "So <code>print</code> shows two lines", s: { o1: { o: 1 } } },
      {
        ch: "+ and *",
        c: "<code>+</code> joins two strings into a new one",
        s: { j: { o: 1 }, jr: { o: 1 } },
      },
      {
        c: "<code>*</code> repeats a string",
        q: [
          "What is <code>'ha' * 3</code>?",
          ["'hahaha'", "'ha3'", "An error"],
          0,
          "* with a string and a whole number repeats the string.",
        ],
        s: { m: { o: 1 }, mr: { o: 1 } },
      },
      { c: "But + can't join text and a number…", s: { bad: { o: 1 }, st: { o: 1 } } },
      { c: "…so turn the number into text first with <code>str()</code>", s: { fix: { o: 1 } } },
    ],
  });

  S("2.1", {
    title: "Indexes count from 0, or from the end",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["word = " + L("'Python'"), "word[0]", "word[5]", "word[-1]", "word[6]"],
      },
      row: { k: "row", x: 184, y: 330, cells: ["P", "y", "t", "h", "o", "n"] },
      pos: { k: "idx", x: 184, y: 412, labels: ["0", "1", "2", "3", "4", "5"] },
      neg: { k: "idx", x: 184, y: 296, labels: ["-6", "-5", "-4", "-3", "-2", "-1"] },
      pl: { k: "lbl", x: 40, y: 418, html: "index" },
      nl: { k: "lbl", x: 40, y: 300, html: "from end" },
      r: { k: "val", x: 300, y: 500, html: "'P'", w: 160 },
      st: { k: "stamp", x: 280, y: 520, html: "IndexError: string index out of range" },
    },
    steps: [
      {
        ch: "From the front",
        c: "A string is a sequence: each character has a position, its <b>index</b>",
        s: { code: { o: 1, hi: 0 }, row: { o: 1 } },
      },
      {
        c: "Counting starts at 0, so the first character is <code>word[0]</code>",
        s: { code: { hi: 1 }, pos: { o: 1 }, pl: { o: 1 }, row: { hot: 0 }, r: { o: 1 } },
      },
      {
        c: "Six characters, so the last index is 5: always the length minus 1",
        q: [
          "<code>word</code> has 6 characters. What is <code>word[5]</code>?",
          ["'n'", "'o'", "An error"],
          0,
          "Indexes go 0 to 5, and index 5 is the sixth character, n.",
        ],
        s: { code: { hi: 2 }, row: { hot: 5 }, r: { html: "'n'" } },
      },
      {
        ch: "From the end",
        c: "Negative indexes count from the end: <code>-1</code> is the last character",
        s: { code: { hi: 3 }, neg: { o: 1 }, nl: { o: 1 }, row: { hot: 5 } },
      },
      {
        ch: "Too far",
        c: "There is no index 6, so Python raises an <code>IndexError</code>",
        q: [
          "What happens with <code>word[6]</code>?",
          ["IndexError", "''", "'P' again"],
          0,
          "Index 6 would be a seventh character, which doesn't exist.",
        ],
        s: { code: { hi: 4 }, row: { hot: null }, r: { o: 0 }, st: { o: 1 } },
      },
    ],
  });

  S("2.3", {
    title: "Join, repeat, test and measure a sequence",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "[1, 2] + [3]",
          "[0] * 3",
          "3 " + K("in") + " [1, 2, 3]",
          "len([4, 8, 1]), min(...), max(...), sum(...)",
        ],
        size: 25,
      },
      a: { k: "row", x: 80, y: 300, cells: ["1", "2"] },
      b: { k: "row", x: 290, y: 300, cells: ["3"] },
      ab: { k: "row", x: 470, y: 300, cells: ["1", "2", "3"] },
      plus: { k: "text", x: 245, y: 312, html: "+" },
      eqs: { k: "text", x: 395, y: 312, html: "→" },
      z: { k: "row", x: 80, y: 420, cells: ["0", "0", "0"] },
      zl: { k: "text", x: 330, y: 432, html: "three copies of [0]" },
      t: { k: "row", x: 80, y: 300, cells: ["1", "2", "3"] },
      tr: { k: "val", x: 400, y: 290, html: "True", w: 150 },
      s4: { k: "row", x: 80, y: 300, cells: ["4", "8", "1"] },
      st: { k: "text", x: 80, y: 420, html: "len 3 &nbsp; min 1 &nbsp; max 8 &nbsp; sum 13" },
    },
    steps: [
      {
        ch: "+ and *",
        c: "<code>+</code> joins two sequences into a new, longer one",
        s: { code: { o: 1, hi: 0 }, a: { o: 1 }, b: { o: 1 }, plus: { o: 1 } },
      },
      { c: "The result holds all the items, in order", d: 3, s: { ab: { o: 1 }, eqs: { o: 1 } } },
      {
        c: "<code>*</code> repeats a sequence",
        q: [
          "What is <code>[0] * 3</code>?",
          ["[0, 0, 0]", "[0]", "[3]"],
          0,
          "* with a whole number repeats the items that many times.",
        ],
        s: { code: { hi: 1 }, z: { o: 1 }, zl: { o: 1 } },
      },
      {
        ch: "in",
        c: "<code>in</code> asks: is this item in the sequence? The answer is True or False",
        s: {
          code: { hi: 2 },
          a: { o: 0 },
          b: { o: 0 },
          ab: { o: 0 },
          plus: { o: 0 },
          eqs: { o: 0 },
          z: { o: 0 },
          zl: { o: 0 },
          t: { o: 1, hot: 2 },
          tr: { o: 1 },
        },
      },
      {
        ch: "Summaries",
        c: "<code>len</code>, <code>min</code>, <code>max</code> and <code>sum</code> sum up a whole sequence in one call",
        q: ["What is <code>sum([4, 8, 1])</code>?", ["13", "8", "3"], 0, "sum adds every item: 4 + 8 + 1."],
        s: { code: { hi: 3 }, t: { o: 0 }, tr: { o: 0 }, s4: { o: 1 } },
      },
      { c: "Each one looks at every item and gives back one value", s: { st: { o: 1 } } },
    ],
  });

  S("2.5", {
    title: "List methods change the list in place",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "nums = [3, 1, 2]",
          "nums.append(5)",
          "nums.pop()",
          "result = nums.sort()",
          "print(nums, result)",
        ],
      },
      tag: { k: "name", x: 80, y: 344, html: "nums" },
      row: { k: "row", x: 220, y: 330, cells: ["3", "1", "2"] },
      pop: { k: "chip", x: 600, y: 336, html: "5", cls: "lo" },
      rt: { k: "name", x: 80, y: 470, html: "result", cls: "b" },
      rv: { k: "val", x: 240, y: 450, html: "None", w: 170, cls: "dim" },
      out: { k: "out", x: 60, y: 600, html: "" },
    },
    steps: [
      { c: "A list, labelled <code>nums</code>", s: { code: { o: 1, hi: 0 }, tag: { o: 1 }, row: { o: 1 } } },
      {
        ch: "append",
        c: "<code>append</code> adds one item to the end of the same list",
        s: { code: { hi: 1 }, row: { cells: ["3", "1", "2", "5"], hot: 3 } },
      },
      {
        ch: "pop",
        c: "<code>pop()</code> takes the last item off and hands it back",
        q: [
          "Which item does <code>nums.pop()</code> remove?",
          ["5, the last one", "3, the first one", "All of them"],
          0,
          "With no argument, pop removes and returns the last item.",
        ],
        s: { code: { hi: 2 }, row: { cells: ["3", "1", "2"], hot: null }, pop: { o: 1 } },
      },
      {
        ch: "sort",
        c: "<code>sort()</code> puts the items in order, changing the list itself",
        s: { code: { hi: 3 }, pop: { o: 0 }, row: { cells: ["1", "2", "3"] } },
      },
      {
        c: "…and returns <code>None</code>, so <code>result</code> labels nothing useful",
        q: [
          "What is in <code>result</code>?",
          ["None", "[1, 2, 3]", "3"],
          0,
          "Methods that change a list return None. Use sorted(nums) for a new sorted list.",
        ],
        s: { rt: { o: 1 }, rv: { o: 1 } },
      },
      {
        c: "Print both: the list changed, the return value is None",
        s: { code: { hi: 4 }, out: { o: 1, html: "[1, 2, 3] None" } },
      },
    ],
  });

  S("2.6", {
    title: "Tuples: fixed records you can unpack",
    actors: {
      code: { k: "code", x: 40, y: 30, lines: ["point = 3, 4", "x, y = point", "point[0] = 9"] },
      tag: { k: "name", x: 80, y: 280, html: "point" },
      row: { k: "row", x: 230, y: 266, cells: ["3", "4"] },
      lock: { k: "lbl", x: 400, y: 288, html: "tuple: can't change" },
      xt: { k: "name", x: 160, y: 430, html: "x", cls: "b" },
      xv: { k: "val", x: 120, y: 480, html: "3", w: 110 },
      yt: { k: "name", x: 330, y: 430, html: "y", cls: "b" },
      yv: { k: "val", x: 290, y: 480, html: "4", w: 110 },
      c1: { k: "chip", x: 237, y: 270, html: "3" },
      c2: { k: "chip", x: 309, y: 270, html: "4" },
      st: { k: "stamp", x: 80, y: 620, html: "TypeError: can't assign to a tuple item" },
    },
    steps: [
      {
        ch: "The comma",
        c: "The comma makes a tuple: <code>3, 4</code> is one value holding two items",
        s: { code: { o: 1, hi: 0 }, tag: { o: 1 }, row: { o: 1 }, lock: { o: 1 } },
      },
      {
        ch: "Unpacking",
        c: "<code>x, y = point</code> unpacks it: one name per item, in order",
        q: [
          "After <code>x, y = point</code>, what is <code>y</code>?",
          ["4", "3", "(3, 4)"],
          0,
          "Items are handed out left to right: x gets 3, y gets 4.",
        ],
        s: { code: { hi: 1 }, xt: { o: 1 }, yt: { o: 1 } },
      },
      { c: "Each name gets its item", s: { c1: { o: 1, x: 137, y: 494 }, c2: { o: 1, x: 307, y: 494 } } },
      {
        ch: "Fixed",
        c: "A tuple can't be changed: assigning to an item is an error",
        s: { code: { hi: 2 }, c1: { o: 0 }, c2: { o: 0 }, xv: { o: 1 }, yv: { o: 1 }, st: { o: 1 } },
      },
      {
        c: "That is the point: a point, a date or a colour is a fixed record. Use a list for things that grow.",
        d: 5,
        s: {},
      },
    ],
  });

  S("3.1", {
    title: "Strings can't change: methods make new ones",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["s = " + L("'cat'"), "s[0] = 'b'", "s.upper()", "s = 'b' + s[1:]"],
      },
      tag: { k: "name", x: 80, y: 290, html: "s" },
      row: { k: "row", x: 170, y: 276, cells: ["c", "a", "t"] },
      st: { k: "stamp", x: 420, y: 290, html: "TypeError" },
      nw: { k: "row", x: 170, y: 410, cells: ["C", "A", "T"] },
      nl: { k: "lbl", x: 420, y: 432, html: "a new string, s unchanged" },
      sl: { k: "row", x: 330, y: 540, cells: ["a", "t"] },
      bb: { k: "row", x: 170, y: 540, cells: ["b"] },
      pl: { k: "text", x: 268, y: 552, html: "+" },
      res: { k: "row", x: 170, y: 276, cells: ["b", "a", "t"] },
    },
    steps: [
      {
        c: "A string is a sequence of characters",
        s: { code: { o: 1, hi: 0 }, tag: { o: 1 }, row: { o: 1 } },
      },
      {
        ch: "Immutable",
        c: "But you can't assign to one position: strings never change",
        q: [
          "What does <code>s[0] = 'b'</code> do?",
          ["TypeError", "s becomes 'bat'", "Nothing"],
          0,
          "Strings are immutable: no part of an existing string can be replaced.",
        ],
        s: { code: { hi: 1 }, row: { hot: 0 }, st: { o: 1 } },
      },
      {
        ch: "Methods",
        c: "Methods like <code>upper()</code> build a <b>new</b> string; <code>s</code> still labels 'cat'",
        s: { code: { hi: 2 }, row: { hot: null }, st: { o: 0 }, nw: { o: 1 }, nl: { o: 1 } },
      },
      {
        ch: "Build a new one",
        c: "To \"change\" a string, build a new one from pieces: <code>'b'</code> plus the slice <code>s[1:]</code>",
        s: {
          code: { hi: 3 },
          nw: { o: 0 },
          nl: { o: 0 },
          bb: { o: 1 },
          sl: { o: 1 },
          pl: { o: 1 },
          row: { hot: [1, 2] },
        },
      },
      {
        c: "…then move the label <code>s</code> to the new string",
        s: { bb: { o: 0 }, sl: { o: 0 }, pl: { o: 0 }, row: { o: 0 }, res: { o: 1 } },
      },
    ],
  });

  S("3.2", {
    title: "f-strings fill gaps with values",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["name = " + L("'Ada'"), "price = 3.5", "f'{name} pays {price:.2f}'"],
      },
      tpl: {
        k: "text",
        x: 60,
        y: 230,
        html:
          C("f'") +
          '<span style="border:3px dashed var(--blue);padding:0 10px;border-radius:8px">name</span>' +
          C(" pays ") +
          '<span style="border:3px dashed var(--an-lo);padding:0 10px;border-radius:8px">price:.2f</span>' +
          C("'"),
      },
      v1: { k: "chip", x: 120, y: 360, html: "'Ada'" },
      v2: { k: "chip", x: 440, y: 360, html: "3.5" },
      spec: { k: "lbl", x: 440, y: 440, html: ":.2f → two decimals" },
      res: { k: "val", x: 60, y: 520, html: "'Ada pays 3.50'", w: 420, h: 90 },
    },
    steps: [
      { c: "The <code>f</code> before the quote makes an f-string", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "The gaps",
        c: "Each <code>{...}</code> is a gap that Python fills with a value",
        s: { code: { hi: 2 }, tpl: { o: 1 } },
      },
      { c: "The value of each expression is worked out…", s: { v1: { o: 1 }, v2: { o: 1 } } },
      {
        ch: "Formatting",
        c: "A colon adds a format: <code>.2f</code> means two decimals",
        q: [
          "How does <code>{price:.2f}</code> show 3.5?",
          ["3.50", "3.5", "4"],
          0,
          ".2f always shows exactly two decimals.",
        ],
        s: { spec: { o: 1 } },
      },
      {
        c: "…and the finished text replaces the template",
        s: { res: { o: 1 }, v1: { y: 530, o: 0 }, v2: { y: 530, o: 0 } },
      },
    ],
  });

  S("3.3", {
    title: "Width, alignment and decimals",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["f'[{7:>5}]'", "f'[{7:<5}]'", "f'[{7:*^5}]'", "f'{1234.5:,.1f}'"],
      },
      r1: { k: "row", x: 200, y: 300, cells: ["", "", "", "", "7"] },
      l1: { k: "lbl", x: 40, y: 322, html: "&gt; right" },
      r2: { k: "row", x: 200, y: 400, cells: ["7", "", "", "", ""] },
      l2: { k: "lbl", x: 40, y: 422, html: "&lt; left" },
      r3: { k: "row", x: 200, y: 500, cells: ["*", "*", "7", "*", "*"] },
      l3: { k: "lbl", x: 40, y: 522, html: "*^ centre" },
      r4: { k: "val", x: 200, y: 600, html: "1,234.5", w: 240, h: 80 },
      l4: { k: "lbl", x: 40, y: 622, html: ", and .1f" },
    },
    steps: [
      {
        ch: "Width",
        c: "<code>:5</code> asks for a field 5 characters wide; <code>&gt;</code> puts the value on the right",
        s: { code: { o: 1, hi: 0 }, r1: { o: 1, hot: 4 }, l1: { o: 1 } },
      },
      {
        ch: "Align",
        c: "<code>&lt;</code> puts it on the left; the rest is padding",
        s: { code: { hi: 1 }, r2: { o: 1, hot: 0 }, l2: { o: 1 } },
      },
      {
        c: "A character before the arrow becomes the padding; <code>^</code> centres",
        q: [
          "What does <code>f'{7:*^5}'</code> show?",
          ["**7**", "7****", "****7"],
          0,
          "^ centres the value, and * fills the space on both sides.",
        ],
        s: { code: { hi: 2 }, r3: { o: 1, hot: 2 }, l3: { o: 1 } },
      },
      {
        ch: "Numbers",
        c: "<code>,</code> groups thousands and <code>.1f</code> keeps one decimal",
        s: { code: { hi: 3 }, r4: { o: 1 }, l4: { o: 1 } },
      },
    ],
  });

  S("3.4", {
    title: "split and join go back and forth",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "line = " + L("'red,green,blue'"),
          "parts = line.split(',')",
          "' + '.join(parts)",
          "line.replace('green', 'gold')",
        ],
      },
      src: { k: "val", x: 60, y: 260, html: "'red,green,blue'", w: 420, h: 80 },
      p1: { k: "chip", x: 60, y: 380, html: "'red'" },
      p2: { k: "chip", x: 240, y: 380, html: "'green'" },
      p3: { k: "chip", x: 460, y: 380, html: "'blue'" },
      lst: { k: "lbl", x: 60, y: 350, html: "a list of 3 strings" },
      j: { k: "val", x: 60, y: 500, html: "'red + green + blue'", w: 540, h: 80 },
      r: { k: "val", x: 60, y: 610, html: "'red,gold,blue'", w: 420, h: 80 },
    },
    steps: [
      { c: "One string with commas between the colours", s: { code: { o: 1, hi: 0 }, src: { o: 1 } } },
      {
        ch: "split",
        c: "<code>split(',')</code> cuts at every comma and gives a list",
        q: [
          "How many items does <code>'red,green,blue'.split(',')</code> give?",
          ["3", "2", "1"],
          0,
          "Two commas cut the text into three pieces.",
        ],
        s: { code: { hi: 1 }, p1: { o: 1 }, p2: { o: 1 }, p3: { o: 1 }, lst: { o: 1 } },
      },
      {
        ch: "join",
        c: "<code>join</code> goes the other way: the separator is the string you call it on",
        s: { code: { hi: 2 }, j: { o: 1 } },
      },
      {
        ch: "replace",
        c: "<code>replace</code> returns a new string; <code>line</code> itself is unchanged",
        s: { code: { hi: 3 }, r: { o: 1 } },
      },
    ],
  });

  S("3.5", {
    title: "Cleaning text: strip, startswith and the is-tests",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "raw = " + L("'  42\\n'"),
          "raw.strip()",
          "'report.txt'.endswith(('.txt', '.md'))",
          "'42'.isdigit(), ''.isdigit()",
        ],
        size: 25,
      },
      row: { k: "row", x: 120, y: 280, cells: ["␣", "␣", "4", "2", "\\n"] },
      cl: { k: "row", x: 264, y: 400, cells: ["4", "2"] },
      cll: { k: "lbl", x: 440, y: 420, html: "spaces and newline gone" },
      e: { k: "val", x: 60, y: 510, html: "True", w: 150 },
      el: { k: "lbl", x: 240, y: 535, html: "any of the endings" },
      d: {
        k: "text",
        x: 60,
        y: 620,
        html: C("True") + ", " + C("False") + " &nbsp;(an empty string is never digits)",
      },
    },
    steps: [
      {
        c: "Text read from a user or file often has spaces and a newline around it",
        s: { code: { o: 1, hi: 0 }, row: { o: 1 } },
      },
      {
        ch: "strip",
        c: "<code>strip()</code> removes whitespace from both ends",
        s: { code: { hi: 1 }, row: { hot: [0, 1, 4] }, cl: { o: 1 }, cll: { o: 1 } },
      },
      {
        ch: "endswith",
        c: "<code>endswith</code> (and <code>startswith</code>) accept a tuple of options",
        s: { code: { hi: 2 }, e: { o: 1 }, el: { o: 1 } },
      },
      {
        ch: "is-tests",
        c: "<code>isdigit()</code> checks that every character is a digit",
        q: [
          "What is <code>''.isdigit()</code>?",
          ["False", "True", "An error"],
          0,
          "The is-methods need at least one character, so an empty string gives False.",
        ],
        s: { code: { hi: 3 }, d: { o: 1 } },
      },
    ],
  });

  S("4.1", {
    title: "A dictionary looks values up by key",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "ages = {'ada': 36, 'bob': 25}",
          "ages['ada']",
          "ages['cy'] = 41",
          K("del") + " ages['bob']",
          "ages['zed']",
        ],
      },
      k1: { k: "chip", x: 80, y: 300, html: "'ada'" },
      v1: { k: "val", x: 300, y: 290, html: "36", w: 120, h: 76 },
      k2: { k: "chip", x: 80, y: 400, html: "'bob'" },
      v2: { k: "val", x: 300, y: 390, html: "25", w: 120, h: 76 },
      k3: { k: "chip", x: 80, y: 500, html: "'cy'" },
      v3: { k: "val", x: 300, y: 490, html: "41", w: 120, h: 76 },
      a1: { k: "arrow", x: 210, y: 328, x2: 290, y2: 328 },
      a2: { k: "arrow", x: 210, y: 428, x2: 290, y2: 428 },
      a3: { k: "arrow", x: 210, y: 528, x2: 290, y2: 528 },
      kl: { k: "lbl", x: 80, y: 256, html: "keys" },
      vl: { k: "lbl", x: 300, y: 256, html: "values" },
      st: { k: "stamp", x: 480, y: 610, html: "KeyError: 'zed'" },
    },
    steps: [
      {
        c: "Each key points to one value",
        s: {
          code: { o: 1, hi: 0 },
          k1: { o: 1 },
          v1: { o: 1 },
          k2: { o: 1 },
          v2: { o: 1 },
          a1: { o: 1 },
          a2: { o: 1 },
          kl: { o: 1 },
          vl: { o: 1 },
        },
      },
      {
        ch: "Read",
        c: "<code>ages['ada']</code> follows the key straight to its value: 36",
        s: { code: { hi: 1 }, k1: { cls: "lo" } },
      },
      {
        ch: "Add",
        c: "Assigning to a new key adds a pair",
        s: { code: { hi: 2 }, k1: { cls: "" }, k3: { o: 1 }, v3: { o: 1 }, a3: { o: 1 } },
      },
      {
        ch: "Delete",
        c: "<code>del</code> removes a key and its value",
        s: { code: { hi: 3 }, k2: { o: 0 }, v2: { o: 0 }, a2: { o: 0 } },
      },
      {
        ch: "Missing",
        c: "Reading a key that isn't there raises a <code>KeyError</code>; check with <code>in</code> or use <code>get</code>",
        q: [
          "What does <code>ages['zed']</code> do?",
          ["KeyError", "None", "0"],
          0,
          "Square brackets need the key to exist. ages.get('zed') would give None instead.",
        ],
        s: { code: { hi: 4 }, st: { o: 1 } },
      },
    ],
  });

  S("4.2", {
    title: "Filling a template from a dictionary",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["t = 'Dear {name}, you owe {due:.2f}'", "d = {'name': 'Ada', 'due': 4.5}", "t.format_map(d)"],
        size: 25,
      },
      tpl: {
        k: "text",
        x: 60,
        y: 240,
        html:
          C("Dear ") +
          '<span style="border:3px dashed var(--blue);padding:0 8px;border-radius:8px">name</span>' +
          C(", you owe ") +
          '<span style="border:3px dashed var(--an-lo);padding:0 8px;border-radius:8px">due:.2f</span>',
      },
      d1: { k: "chip", x: 100, y: 380, html: "'name' → 'Ada'" },
      d2: { k: "chip", x: 470, y: 380, html: "'due' → 4.5" },
      res: { k: "val", x: 60, y: 520, html: "'Dear Ada, you owe 4.50'", w: 660, h: 90 },
    },
    steps: [
      { c: "A template is a plain string with named gaps", s: { code: { o: 1, hi: 0 }, tpl: { o: 1 } } },
      { c: "The data arrives later, in a dictionary", s: { code: { hi: 1 }, d1: { o: 1 }, d2: { o: 1 } } },
      {
        ch: "format_map",
        c: "<code>format_map(d)</code> fills each gap with the value of the key of the same name",
        q: [
          "Which value fills <code>{due:.2f}</code>?",
          ["4.50", "'due'", "4.5"],
          0,
          "The key due gives 4.5, and the format spec .2f shows it with two decimals.",
        ],
        s: { code: { hi: 2 }, d1: { y: 250, x: 160, o: 0 }, d2: { y: 250, x: 520, o: 0 }, res: { o: 1 } },
      },
    ],
  });

  S("4.3", {
    title: "get, setdefault and items",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "stock = {'tea': 3}",
          "stock.get('jam', 0)",
          "stock.setdefault('jam', 5)",
          "list(stock.items())",
        ],
        size: 25,
      },
      k1: { k: "chip", x: 80, y: 300, html: "'tea'" },
      v1: { k: "val", x: 280, y: 290, html: "3", w: 100, h: 76 },
      k2: { k: "chip", x: 80, y: 400, html: "'jam'" },
      v2: { k: "val", x: 280, y: 390, html: "5", w: 100, h: 76 },
      g: { k: "text", x: 440, y: 300, w: 340, html: "no 'jam': <b>0</b> comes back, nothing added" },
      sd: { k: "text", x: 440, y: 400, w: 340, html: "no 'jam': adds it with 5" },
      out: { k: "out", x: 60, y: 560, html: "" },
    },
    steps: [
      { c: "A dictionary with one key", s: { code: { o: 1, hi: 0 }, k1: { o: 1 }, v1: { o: 1 } } },
      {
        ch: "get",
        c: "<code>get(key, default)</code> gives the default when the key is missing, with no KeyError",
        q: [
          "After <code>stock.get('jam', 0)</code>, is 'jam' in the dictionary?",
          ["No", "Yes, with 0", "Yes, with None"],
          0,
          "get only reads. It never adds a key.",
        ],
        s: { code: { hi: 1 }, g: { o: 1 } },
      },
      {
        ch: "setdefault",
        c: "<code>setdefault</code> also reads, but adds the key first if it is missing",
        s: { code: { hi: 2 }, g: { o: 0 }, sd: { o: 1 }, k2: { o: 1 }, v2: { o: 1 } },
      },
      {
        ch: "items",
        c: "<code>items()</code> gives the keys and values together, as pairs",
        s: { code: { hi: 3 }, sd: { o: 0 }, out: { o: 1, html: "[('tea', 3), ('jam', 5)]" } },
      },
    ],
  });

  S("5.1", {
    title: "print's sep and end",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "print('a', 'b', 'c')",
          "print('a', 'b', 'c', sep='-')",
          "print('Loading', end='')",
          "print('...')",
        ],
      },
      o1: { k: "text", x: 60, y: 300, html: C("a b c") },
      l1: { k: "lbl", x: 300, y: 312, html: "sep is a space by default" },
      o2: { k: "text", x: 60, y: 380, html: C("a-b-c") },
      l2: { k: "lbl", x: 300, y: 392, html: "sep='-'" },
      o3: { k: "text", x: 60, y: 460, html: C("Loading") },
      cur: { k: "text", x: 210, y: 460, html: '<b style="color:var(--blue)">|</b>' },
      o4: { k: "text", x: 60, y: 460, html: C("Loading...") },
      l4: { k: "lbl", x: 300, y: 472, html: "end='' : no new line" },
    },
    steps: [
      {
        ch: "sep",
        c: "print puts <code>sep</code> between the values: a space unless you say otherwise",
        s: { code: { o: 1, hi: 0 }, o1: { o: 1 }, l1: { o: 1 } },
      },
      {
        c: "<code>sep='-'</code> changes what goes between them",
        s: { code: { hi: 1 }, o2: { o: 1 }, l2: { o: 1 } },
      },
      {
        ch: "end",
        c: "<code>end</code> goes after the last value; it is a new line by default. <code>end=''</code> keeps the cursor on the same line",
        s: { code: { hi: 2 }, o3: { o: 1 }, cur: { o: 1 } },
      },
      {
        c: "So the next print carries on right there",
        q: [
          "Where does <code>print('...')</code> appear?",
          ["Right after Loading, on the same line", "On a new line", "Before Loading"],
          0,
          "The first print ended with '' instead of a new line.",
        ],
        s: { code: { hi: 3 }, o3: { o: 0 }, cur: { o: 0 }, o4: { o: 1 }, l4: { o: 1 } },
      },
    ],
  });

  S("5.2", {
    title: "Swapping, unpacking and sharing",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "a, b = 1, 2",
          "a, b = b, a",
          "first, *rest = [5, 6, 7]",
          "x = y = []",
          "x.append(1)" + Cm("  # y sees it too"),
        ],
        size: 25,
      },
      at: { k: "name", x: 80, y: 310, html: "a" },
      bt: { k: "name", x: 80, y: 410, html: "b" },
      av: { k: "val", x: 160, y: 290, html: "1", w: 100, h: 76 },
      bv: { k: "val", x: 160, y: 390, html: "2", w: 100, h: 76 },
      tup: { k: "chip", x: 400, y: 340, html: "(2, 1)" },
      tl: { k: "lbl", x: 400, y: 300, html: "right side first" },
      ft: { k: "name", x: 80, y: 310, html: "first" },
      fv: { k: "val", x: 220, y: 290, html: "5", w: 100, h: 76 },
      rt: { k: "name", x: 80, y: 410, html: "rest" },
      rv: { k: "row", x: 220, y: 396, cells: ["6", "7"] },
      xt: { k: "name", x: 80, y: 520, html: "x" },
      yt: { k: "name", x: 80, y: 600, html: "y" },
      lv: { k: "row", x: 300, y: 550, cells: ["&nbsp;"] },
      ax: { k: "arrow", x: 130, y: 540, x2: 290, y2: 575 },
      ay: { k: "arrow", x: 130, y: 620, x2: 290, y2: 595 },
    },
    steps: [
      {
        ch: "Swap",
        c: "Two names, two values",
        s: { code: { o: 1, hi: 0 }, at: { o: 1 }, bt: { o: 1 }, av: { o: 1 }, bv: { o: 1 } },
      },
      {
        c: "<code>a, b = b, a</code>: Python builds the right side first, a tuple (2, 1)…",
        s: { code: { hi: 1 }, tup: { o: 1 }, tl: { o: 1 } },
      },
      {
        c: "…then unpacks it into the names. The values have swapped",
        q: [
          "After <code>a, b = b, a</code>, what is <code>a</code>?",
          ["2", "1", "(2, 1)"],
          0,
          "The right side became (2, 1) before any name changed, so a gets 2.",
        ],
        s: { tup: { o: 0 }, tl: { o: 0 }, av: { html: "2" }, bv: { html: "1" } },
      },
      {
        ch: "Star",
        c: "A starred name collects whatever is left into a list",
        s: {
          code: { hi: 2 },
          at: { o: 0 },
          bt: { o: 0 },
          av: { o: 0 },
          bv: { o: 0 },
          ft: { o: 1 },
          fv: { o: 1 },
          rt: { o: 1 },
          rv: { o: 1 },
        },
      },
      {
        ch: "Sharing",
        c: "<code>x = y = []</code> puts two labels on <b>one</b> list",
        s: { code: { hi: 3 }, xt: { o: 1 }, yt: { o: 1 }, lv: { o: 1 }, ax: { o: 1 }, ay: { o: 1 } },
      },
      {
        c: "So a change made through <code>x</code> shows through <code>y</code> too",
        q: [
          "After <code>x.append(1)</code>, what is <code>y</code>?",
          ["[1]", "[]", "None"],
          0,
          "x and y are two names for the same list object.",
        ],
        s: { code: { hi: 4 }, lv: { cells: ["1"] } },
      },
    ],
  });

  S("5.3", {
    title: "if, elif, else: the first true branch wins",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "temp = 18",
          K("if") + " temp > 25:",
          "    print('hot')",
          K("elif") + " temp > 15:",
          "    print('mild')",
          K("else") + ":",
          "    print('cold')",
        ],
        size: 25,
        w: 400,
      },
      q1: { k: "box", x: 460, y: 60, html: "18 > 25 ?" },
      a1: { k: "chip", x: 640, y: 58, html: "False" },
      q2: { k: "box", x: 460, y: 150, html: "18 > 15 ?" },
      a2: { k: "chip", x: 640, y: 148, html: "True", cls: "lo" },
      skip: { k: "lbl", x: 460, y: 250, html: "else: skipped" },
      out: { k: "out", x: 60, y: 420, html: "" },
      ind: {
        k: "card",
        x: 40,
        y: 520,
        html: "The indented lines are the block that belongs to each branch.",
      },
    },
    steps: [
      { c: "Python tests the conditions from the top", s: { code: { o: 1, hi: 0 } } },
      {
        c: "The <code>if</code> condition: 18 > 25 is False, so its block is skipped",
        s: { code: { hi: 1 }, q1: { o: 1 }, a1: { o: 1 } },
      },
      {
        c: "Next, <code>elif</code>: 18 > 15 is True",
        q: [
          "Which line runs?",
          ["print('mild')", "print('hot')", "print('mild') and print('cold')"],
          0,
          "The first true branch runs, and then the whole if statement is finished.",
        ],
        s: { code: { hi: 3 }, q2: { o: 1 }, a2: { o: 1 } },
      },
      { c: "Its block runs…", s: { code: { hi: 4 }, out: { o: 1, html: "mild" } } },
      {
        c: "…and the rest is skipped: only one branch ever runs",
        s: { code: { hi: 5 }, skip: { o: 1 }, ind: { o: 1 } },
      },
    ],
  });

  S("5.4", {
    title: "and / or stop as soon as they know",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "0 <= x < 10",
          "x > 0 " + K("and") + " 10 / x > 1",
          "name " + K("or") + " 'guest'",
          "value " + K("is") + " None",
        ],
      },
      ch: { k: "text", x: 60, y: 290, html: C("0 <= x") + " and " + C("x < 10") },
      chl: { k: "lbl", x: 60, y: 340, html: "a chain is two comparisons joined by and" },
      x0: { k: "chip", x: 60, y: 400, html: "x = 0" },
      s1: { k: "box", x: 260, y: 395, html: "x > 0 → False" },
      s2: { k: "box", x: 540, y: 395, html: "10 / x", cls: "dim" },
      sl: {
        k: "text",
        x: 60,
        y: 480,
        w: 700,
        html: "and already knows the answer, so <b>10 / x</b> never runs: no ZeroDivisionError",
      },
      o1: { k: "text", x: 60, y: 580, html: C("'' or 'guest'") + " → " + C("'guest'") },
      nn: { k: "text", x: 60, y: 650, html: "<code>is None</code>: the way to test for None" },
    },
    steps: [
      {
        ch: "Chains",
        c: "Comparisons give True or False, and can be chained",
        s: { code: { o: 1, hi: 0 }, ch: { o: 1 }, chl: { o: 1 } },
      },
      {
        ch: "and",
        c: "<code>and</code> checks the left side first",
        s: { code: { hi: 1 }, x0: { o: 1 }, s1: { o: 1 } },
      },
      {
        c: "If the left side is False, the whole thing is False…",
        q: [
          "With x = 0, does <code>10 / x</code> run?",
          ["No", "Yes, and it crashes", "Yes, and gives 0"],
          0,
          "False and anything is False, so Python stops before the division.",
        ],
        s: { s2: { o: 1 }, sl: { o: 1 } },
      },
      {
        ch: "or",
        c: "<code>or</code> gives the first true value: an empty name falls back to 'guest'",
        s: { code: { hi: 2 }, o1: { o: 1 } },
      },
      {
        ch: "is",
        c: "<code>==</code> compares values; <code>is</code> checks it is the very same object, which is how you test for None",
        s: { code: { hi: 3 }, nn: { o: 1 } },
      },
    ],
  });

  S("5.6", {
    title: "enumerate, zip, break and continue",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("for") + " i, n " + K("in") + " enumerate([4, -1, 9, 0]):",
          "    " + K("if") + " n < 0: " + K("continue"),
          "    " + K("if") + " n == 0: " + K("break"),
          "    print(i, n)",
        ],
        size: 25,
      },
      row: { k: "row", x: 200, y: 260, cells: ["4", "-1", "9", "0"] },
      idx: { k: "idx", x: 200, y: 342, labels: ["0", "1", "2", "3"] },
      il: { k: "lbl", x: 200, y: 380, html: "i from enumerate" },
      sk: { k: "lbl", x: 510, y: 270, html: "continue: next item" },
      bk: { k: "lbl", x: 510, y: 270, html: "break: leave the loop" },
      out: { k: "out", x: 60, y: 420, html: "" },
      z: {
        k: "text",
        x: 60,
        y: 560,
        w: 700,
        html: C("zip(['a', 'b'], [1, 2])") + " → pairs " + C("('a', 1), ('b', 2)"),
      },
    },
    steps: [
      {
        ch: "enumerate",
        c: "<code>enumerate</code> hands out each item with its position",
        s: { code: { o: 1, hi: 0 }, row: { o: 1 }, idx: { o: 1 }, il: { o: 1 }, out: { o: 1 } },
      },
      {
        c: "i = 0, n = 4: neither test fires, so it prints",
        s: { code: { hi: 3 }, row: { hot: 0 }, out: { html: "0 4" } },
      },
      {
        ch: "continue",
        c: "n = -1: <code>continue</code> jumps straight to the next item",
        s: { code: { hi: 1 }, row: { hot: 1 }, sk: { o: 1 } },
      },
      {
        c: "i = 2, n = 9: printed",
        s: { code: { hi: 3 }, row: { hot: 2 }, sk: { o: 0 }, out: { html: "0 4<br>2 9" } },
      },
      {
        ch: "break",
        c: "n = 0: <code>break</code> ends the whole loop",
        q: [
          "What does the loop print in total?",
          ["0 4 and 2 9", "0 4, 1 -1, 2 9", "Nothing"],
          0,
          "-1 was skipped by continue, and 0 stopped the loop with break.",
        ],
        s: { code: { hi: 2 }, row: { hot: 3 }, bk: { o: 1 } },
      },
      {
        ch: "zip",
        c: "<code>zip</code> walks two sequences side by side, in pairs",
        s: { code: { hi: -1 }, bk: { o: 0 }, z: { o: 1 } },
      },
    ],
  });

  S("5.7", {
    title: "A list comprehension is a loop in one line",
    actors: {
      loop: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "squares = []",
          K("for") + " n " + K("in") + " range(6):",
          "    " + K("if") + " n % 2 == 0:",
          "        squares.append(n * n)",
        ],
        size: 25,
      },
      comp: {
        k: "code",
        x: 40,
        y: 230,
        lines: [
          "squares = [" +
            L("n * n") +
            " " +
            K("for") +
            " n " +
            K("in") +
            " range(6) " +
            K("if") +
            " n % 2 == 0]",
        ],
        size: 21,
      },
      l1: { k: "lbl", x: 60, y: 300, html: "what to keep" },
      l2: { k: "lbl", x: 300, y: 300, html: "the loop" },
      l3: { k: "lbl", x: 560, y: 300, html: "the filter" },
      src: { k: "row", x: 80, y: 380, cells: ["0", "1", "2", "3", "4", "5"] },
      res: { k: "row", x: 80, y: 520, cells: ["0", "4", "16"] },
      rl: { k: "lbl", x: 330, y: 542, html: "even n, squared" },
    },
    steps: [
      { ch: "The loop", c: "The long way: start empty, loop, test, append", s: { loop: { o: 1 } } },
      {
        ch: "The comprehension",
        c: "A comprehension says the same thing inside square brackets",
        s: { comp: { o: 1 } },
      },
      {
        c: "Read it in three parts: what to keep, the loop, and an optional filter",
        s: { l1: { o: 1 }, l2: { o: 1 }, l3: { o: 1 } },
      },
      { c: "The filter lets only the even numbers through…", s: { src: { o: 1, hot: [0, 2, 4] } } },
      {
        c: "…and each one is squared into the new list",
        q: [
          "What is the result?",
          ["[0, 4, 16]", "[0, 1, 4, 9, 16, 25]", "[4, 16]"],
          0,
          "0, 2 and 4 pass the filter, and their squares are 0, 4 and 16.",
        ],
        s: { res: { o: 1 }, rl: { o: 1 } },
      },
    ],
  });

  S("6.2", {
    title: "Reassigning a parameter vs changing a list",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " grow(n, items):",
          "    n = n + 1",
          "    items.append(n)",
          "",
          "count = 1; box = []",
          "grow(count, box)",
        ],
        size: 25,
      },
      callr: { k: "lbl", x: 60, y: 330, html: "caller" },
      fnr: { k: "lbl", x: 440, y: 330, html: "inside grow" },
      ct: { k: "name", x: 60, y: 380, html: "count" },
      cv: { k: "val", x: 60, y: 440, html: "1", w: 90, h: 70 },
      bt: { k: "name", x: 60, y: 540, html: "box" },
      bl: { k: "row", x: 260, y: 560, cells: ["&nbsp;"] },
      nt: { k: "name", x: 440, y: 380, html: "n", cls: "b" },
      nv: { k: "val", x: 520, y: 440, html: "2", w: 90, h: 70 },
      it: { k: "name", x: 440, y: 540, html: "items", cls: "b" },
      a1: { k: "arrow", x: 130, y: 560, x2: 252, y2: 590 },
      a2: { k: "arrow", x: 440, y: 560, x2: 370, y2: 590 },
      an: { k: "arrow", x: 470, y: 420, x2: 160, y2: 470 },
    },
    steps: [
      {
        c: "The caller has a number and an empty list",
        s: {
          code: { o: 1, hi: 4 },
          callr: { o: 1 },
          ct: { o: 1 },
          cv: { o: 1 },
          bt: { o: 1 },
          bl: { o: 1 },
          a1: { o: 1 },
        },
      },
      {
        ch: "The call",
        c: "Calling <code>grow</code> makes new local names for the same objects",
        s: { code: { hi: 5 }, fnr: { o: 1 }, nt: { o: 1 }, it: { o: 1 }, a2: { o: 1 }, an: { o: 1 } },
      },
      {
        ch: "Reassign",
        c: "<code>n = n + 1</code> moves only the local label <code>n</code> to a new value",
        q: [
          "After the call, what is <code>count</code>?",
          ["1", "2", "None"],
          0,
          "Reassigning n inside the function moves n, never the caller's count.",
        ],
        s: { code: { hi: 1 }, an: { o: 0 }, nv: { o: 1 } },
      },
      {
        ch: "Mutate",
        c: "<code>items.append</code> changes the one shared list, so the caller's <code>box</code> sees it",
        s: { code: { hi: 2 }, bl: { cells: ["2"] } },
      },
      {
        c: "Rule: assigning to a parameter never reaches the caller; changing a list or dictionary does",
        d: 5,
        s: { code: { hi: -1 } },
      },
    ],
  });

  S("6.3", {
    title: "Positional, keyword and default arguments",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " brew(tea, cups=1, milk=False):",
          "    ...",
          "brew('green')",
          "brew('black', 2)",
          "brew('chai', milk=True)",
        ],
        size: 25,
      },
      p1: { k: "box", x: 60, y: 300, html: "<small>tea</small>&nbsp;" },
      p2: { k: "box", x: 300, y: 300, html: "<small>cups</small>1" },
      p3: { k: "box", x: 540, y: 300, html: "<small>milk</small>False" },
      dl: { k: "lbl", x: 300, y: 400, html: "defaults fill the gaps" },
      a1: { k: "chip", x: 60, y: 460, html: "'green'" },
      a2: { k: "chip", x: 300, y: 460, html: "2" },
      a3: { k: "chip", x: 470, y: 460, html: "milk=True", cls: "lo" },
    },
    steps: [
      {
        c: "Three parameters; two have defaults",
        s: { code: { o: 1, hi: 0 }, p1: { o: 1 }, p2: { o: 1 }, p3: { o: 1 }, dl: { o: 1 } },
      },
      { c: "Here comes the first call's argument", d: 2.5, s: { code: { hi: 2 }, a1: { o: 1 } } },
      {
        ch: "Positional",
        c: "<code>brew('green')</code>: the one argument fills <code>tea</code>; the rest keep their defaults",
        s: { code: { hi: 2 }, a1: { x: 70, y: 316, o: 0 }, p1: { html: "<small>tea</small>'green'" } },
      },
      {
        c: "<code>brew('black', 2)</code>: positional arguments fill parameters in order",
        s: {
          code: { hi: 3 },
          a1: { o: 0 },
          a2: { o: 0 },
          p1: { html: "<small>tea</small>'black'" },
          a2: { o: 0, x: 310, y: 316 },
          p2: { html: "<small>cups</small>2" },
        },
      },
      {
        ch: "Keyword",
        c: "<code>milk=True</code> matches by name, so <code>cups</code> can stay at its default",
        q: [
          "In <code>brew('chai', milk=True)</code>, what is <code>cups</code>?",
          ["1", "True", "An error"],
          0,
          "milk is given by name, and cups wasn't given, so it keeps its default 1.",
        ],
        s: {
          code: { hi: 4 },
          a2: { o: 0 },
          p1: { html: "<small>tea</small>'chai'" },
          p2: { html: "<small>cups</small>1" },
          a3: { o: 0, x: 550, y: 316 },
          p3: { html: "<small>milk</small>True" },
        },
      },
    ],
  });

  S("6.4", {
    title: "*args collects, *seq spreads",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " total(*nums):",
          "    " + K("return") + " sum(nums)",
          "total(1, 2, 3)",
          "values = [4, 5]",
          "total(*values)",
        ],
        size: 25,
      },
      a1: { k: "chip", x: 60, y: 320, html: "1" },
      a2: { k: "chip", x: 160, y: 320, html: "2" },
      a3: { k: "chip", x: 260, y: 320, html: "3" },
      tup: { k: "row", x: 460, y: 316, cells: ["1", "2", "3"] },
      tl: { k: "lbl", x: 460, y: 290, html: "nums: a tuple" },
      lst: { k: "row", x: 60, y: 480, cells: ["4", "5"] },
      b1: { k: "chip", x: 300, y: 484, html: "4" },
      b2: { k: "chip", x: 400, y: 484, html: "5" },
      bl: { k: "lbl", x: 300, y: 450, html: "two separate arguments" },
    },
    steps: [
      {
        ch: "Collect",
        c: "In a definition, <code>*nums</code> collects any number of positional arguments",
        s: { code: { o: 1, hi: 0 } },
      },
      { c: "Three arguments go in…", s: { code: { hi: 2 }, a1: { o: 1 }, a2: { o: 1 }, a3: { o: 1 } } },
      {
        c: "…and arrive as one tuple",
        q: [
          "What type is <code>nums</code> inside the function?",
          ["A tuple", "A list", "Three ints"],
          0,
          "*args always packs the extra positional arguments into a tuple.",
        ],
        s: {
          a1: { x: 470, y: 320, o: 0 },
          a2: { x: 545, y: 320, o: 0 },
          a3: { x: 620, y: 320, o: 0 },
          tup: { o: 1 },
          tl: { o: 1 },
        },
      },
      {
        ch: "Spread",
        c: "In a call, <code>*values</code> does the opposite: it spreads a list out",
        s: { code: { hi: 4 }, lst: { o: 1 } },
      },
      {
        c: "so <code>total(*values)</code> is the same as <code>total(4, 5)</code>",
        s: { b1: { o: 1 }, b2: { o: 1 }, bl: { o: 1 } },
      },
    ],
  });

  S("7.1", {
    title: "One operation, many types",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: ["len('hello')", "len([3, 1, 2])", "len({'a': 1})", "1 + 2;  'a' + 'b'"],
      },
      s1: { k: "box", x: 60, y: 320, html: "<small>str</small>'hello'" },
      r1: { k: "chip", x: 360, y: 326, html: "5" },
      s2: { k: "box", x: 60, y: 420, html: "<small>list</small>[3, 1, 2]" },
      r2: { k: "chip", x: 360, y: 426, html: "3" },
      s3: { k: "box", x: 60, y: 520, html: "<small>dict</small>{'a': 1}" },
      r3: { k: "chip", x: 360, y: 526, html: "1" },
      q: { k: "text", x: 460, y: 330, w: 320, html: "Each object answers in its own way" },
      pl: { k: "text", x: 60, y: 630, html: "+ adds numbers, but joins strings" },
    },
    steps: [
      {
        ch: "Objects",
        c: "Every value is an object with its own data and its own methods",
        s: { code: { o: 1 }, s1: { o: 1 }, s2: { o: 1 }, s3: { o: 1 } },
      },
      {
        ch: "Polymorphism",
        c: "<code>len</code> asks each object for its length…",
        s: { code: { hi: 0 }, r1: { o: 1 } },
      },
      { c: "…a list counts items…", s: { code: { hi: 1 }, r2: { o: 1 } } },
      {
        c: "…a dictionary counts keys",
        q: [
          "What is <code>len({'a': 1})</code>?",
          ["1", "2", "An error"],
          0,
          "A dictionary's length is its number of keys.",
        ],
        s: { code: { hi: 2 }, r3: { o: 1 }, q: { o: 1 } },
      },
      {
        ch: "Duck typing",
        c: 'Code that only needs "something with a length" works with all of them: what an object can do matters, not its exact type',
        d: 5,
        s: { code: { hi: 3 }, pl: { o: 1 } },
      },
    ],
  });

  S("7.3", {
    title: "Class attributes are shared, instance attributes are not",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("class") + " Dog:",
          "    kind = 'canine'",
          "    " + K("def") + " __init__(self, name):",
          "        self.name = name",
          "a = Dog('Rex'); b = Dog('Fido')",
        ],
        size: 25,
      },
      cls: { k: "box", x: 260, y: 300, w: 280, html: "<small>class Dog</small>kind = 'canine'" },
      oa: { k: "box", x: 60, y: 500, w: 260, html: "<small>a</small>name = 'Rex'" },
      ob: { k: "box", x: 480, y: 500, w: 260, html: "<small>b</small>name = 'Fido'" },
      l1: { k: "arrow", x: 190, y: 500, x2: 320, y2: 395 },
      l2: { k: "arrow", x: 610, y: 500, x2: 480, y2: 395 },
      look: {
        k: "text",
        x: 60,
        y: 640,
        w: 700,
        html: C("a.kind") + ": not on a, so Python looks in the class",
      },
    },
    steps: [
      {
        ch: "The class",
        c: "<code>kind</code> is set in the class body: one value, stored on the class",
        s: { code: { o: 1, hi: 1 }, cls: { o: 1 } },
      },
      {
        ch: "Instances",
        c: "Each object gets its own <code>name</code> in <code>__init__</code>",
        s: { code: { hi: 4 }, oa: { o: 1 }, ob: { o: 1 } },
      },
      { c: "Both instances point back to their class", s: { l1: { o: 1 }, l2: { o: 1 } } },
      {
        ch: "Lookup",
        c: "<code>a.kind</code> isn't stored on <code>a</code>, so Python finds it on the class",
        q: [
          "Where does <code>b.kind</code> come from?",
          ["The class: one shared value", "b's own copy", "a"],
          0,
          "Attributes not found on the object are looked up on its class, which every instance shares.",
        ],
        s: { look: { o: 1 }, cls: { cls: "lo" } },
      },
    ],
  });

  S("7.4", {
    title: "Inheritance: override what differs, super() for the rest",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("class") + " Animal:",
          "    " + K("def") + " speak(self): " + K("return") + " '...'",
          K("class") + " Cat(Animal):",
          "    " + K("def") + " speak(self): " + K("return") + " 'Meow'",
          "isinstance(Cat(), Animal)",
        ],
        size: 25,
      },
      par: { k: "box", x: 260, y: 290, w: 280, html: "<small>Animal</small>speak → '...'" },
      ch: { k: "box", x: 260, y: 480, w: 280, html: "<small>Cat(Animal)</small>speak → 'Meow'" },
      up: { k: "arrow", x: 400, y: 480, x2: 400, y2: 385 },
      il: { k: "lbl", x: 420, y: 420, html: "inherits from" },
      r: { k: "val", x: 60, y: 600, html: "True", w: 140, h: 76 },
      rl: { k: "text", x: 230, y: 615, html: "a Cat <b>is an</b> Animal" },
    },
    steps: [
      {
        ch: "Parent",
        c: "<code>Animal</code> defines <code>speak</code>",
        s: { code: { o: 1, hi: 1 }, par: { o: 1 } },
      },
      {
        ch: "Child",
        c: "<code>class Cat(Animal)</code> inherits everything from Animal",
        s: {
          code: { hi: 2 },
          ch: { o: 1, html: "<small>Cat(Animal)</small>(nothing yet)" },
          up: { o: 1 },
          il: { o: 1 },
        },
      },
      {
        ch: "Override",
        c: "Defining <code>speak</code> again in Cat overrides the parent's version",
        q: [
          "What does <code>Cat().speak()</code> return?",
          ["'Meow'", "'...'", "Both"],
          0,
          "Python looks on Cat first and finds Cat's own speak, so the parent's version isn't used.",
        ],
        s: { code: { hi: 3 }, ch: { html: "<small>Cat(Animal)</small>speak → 'Meow'" } },
      },
      {
        ch: "isinstance",
        c: "<code>isinstance</code> counts subclasses: a Cat is an Animal",
        s: { code: { hi: 4 }, r: { o: 1 }, rl: { o: 1 } },
      },
    ],
  });

  S("7.5", {
    title: "An abstract base class is a promise subclasses must keep",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("from") + " abc " + K("import") + " ABC, abstractmethod",
          K("class") + " Shape(ABC):",
          "    @abstractmethod",
          "    " + K("def") + " area(self): ...",
          K("class") + " Square(Shape): ..." + Cm("  # no area yet"),
        ],
        size: 24,
      },
      base: {
        k: "box",
        x: 260,
        y: 300,
        w: 300,
        html: "<small>Shape (abstract)</small>area: must be provided",
      },
      sq: { k: "box", x: 260, y: 480, w: 300, html: "<small>Square(Shape)</small>area: missing" },
      st: { k: "stamp", x: 140, y: 610, html: "TypeError: can't instantiate Square" },
      ok: { k: "text", x: 140, y: 610, html: 'add area to Square → <b class="an-ok">Square() works</b>' },
    },
    steps: [
      { c: "An abstract method has a name but no real body", s: { code: { o: 1, hi: 3 }, base: { o: 1 } } },
      { c: "A subclass that hasn't written <code>area</code> yet…", s: { code: { hi: 4 }, sq: { o: 1 } } },
      {
        c: "…can't be created: Python stops you before a half-finished object exists",
        q: [
          "What does <code>Square()</code> do?",
          ["TypeError", "Makes a Square", "Returns None"],
          0,
          "An unfinished subclass of an abstract class can't be instantiated.",
        ],
        s: { st: { o: 1 } },
      },
      {
        c: "Write <code>area</code> in Square and the promise is kept",
        s: { st: { o: 0 }, sq: { html: "<small>Square(Shape)</small>area: written" }, ok: { o: 1 } },
      },
    ],
  });

  S("8.1", {
    title: "An exception travels up until something handles it",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " check(age):",
          "    " + K("if") + " age < 0: " + K("raise") + " ValueError('age < 0')",
          K("def") + " sign_up(age): check(age)",
          "sign_up(-3)",
        ],
        size: 25,
      },
      f1: { k: "box", x: 160, y: 500, w: 400, html: "<small>called first</small>main program: sign_up(-3)" },
      f2: { k: "box", x: 160, y: 400, w: 400, html: "<small>then</small>sign_up: check(age)" },
      f3: { k: "box", x: 160, y: 300, w: 400, html: "<small>then</small>check: raise ValueError" },
      ex: { k: "name", x: 600, y: 270, html: "ValueError" },
      tb: { k: "err", x: 40, y: 610, html: "Traceback …<br><b>ValueError: age &lt; 0</b>" },
    },
    steps: [
      {
        ch: "The calls",
        c: "Each call sits on top of the one that made it",
        s: { code: { o: 1, hi: 3 }, f1: { o: 1 } },
      },
      {
        c: "<code>sign_up</code> calls <code>check</code>",
        s: { code: { hi: 2 }, f2: { o: 1 }, f3: { o: 1 } },
      },
      {
        ch: "raise",
        c: "<code>raise</code> stops <code>check</code> right there and throws the exception",
        s: { code: { hi: 1 }, ex: { o: 1 } },
      },
      { c: "Nobody catches it in sign_up, so it travels up again…", s: { f3: { o: 0 }, ex: { y: 370 } } },
      {
        c: "…and out of the program, which stops with a traceback",
        q: [
          "What does the last line of the traceback name?",
          ["ValueError: age < 0", "sign_up", "check"],
          0,
          "The last line gives the exception type and the message you wrote.",
        ],
        s: { f2: { o: 0 }, ex: { y: 470 }, tb: { o: 1 } },
      },
    ],
  });

  S("8.2", {
    title: "try / except catches the exception",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("try") + ":",
          "    n = int('abc')",
          "    print('never')",
          K("except") + " ValueError " + K("as") + " e:",
          "    print('bad number:', e)",
          "print('carry on')",
        ],
        size: 25,
        w: 450,
      },
      ex: { k: "name", x: 520, y: 80, html: "ValueError" },
      sk: { k: "lbl", x: 520, y: 128, html: "rest of try: skipped" },
      out: { k: "out", x: 60, y: 440, w: 700, html: "" },
    },
    steps: [
      { c: "The risky line goes inside <code>try</code>", s: { code: { o: 1, hi: 1 }, out: { o: 1 } } },
      {
        c: "<code>int('abc')</code> raises a ValueError: the rest of the try block is skipped",
        s: { ex: { o: 1 }, sk: { o: 1 }, code: { hi: 2 } },
      },
      {
        ch: "except",
        c: "Python jumps to the matching <code>except</code>; <code>e</code> holds the exception",
        q: [
          "Is <code>print('never')</code> run?",
          ["No", "Yes", "Only if there's no error"],
          0,
          "Once an exception happens in try, Python jumps straight to except. Here there's always an error, so it never runs.",
        ],
        s: {
          code: { hi: 4 },
          ex: { y: 190 },
          out: { html: "bad number: invalid literal for int() with base 10: 'abc'" },
        },
      },
      {
        c: "The error is handled, so the program carries on after the try statement",
        s: {
          code: { hi: 5 },
          ex: { o: 0 },
          sk: { o: 0 },
          out: { html: "bad number: invalid literal for int() with base 10: 'abc'<br>carry on" },
        },
      },
    ],
  });

  S("8.3", {
    title: "else runs on success, finally always runs",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("try") + ":",
          "    x = int(text)",
          K("except") + " ValueError:",
          "    print('bad')",
          K("else") + ":",
          "    print('got', x)",
          K("finally") + ":",
          "    print('done')",
        ],
        size: 23,
        w: 410,
      },
      in1: { k: "chip", x: 480, y: 40, html: "text = '7'" },
      in2: { k: "chip", x: 480, y: 40, html: "text = 'x'", cls: "lo" },
      out: { k: "out", x: 60, y: 460, html: "" },
    },
    steps: [
      {
        ch: "Success",
        c: "With <code>'7'</code> the try block works…",
        s: { code: { o: 1, hi: 1 }, in1: { o: 1 }, out: { o: 1 } },
      },
      {
        c: "…so <code>except</code> is skipped and <code>else</code> runs",
        s: { code: { hi: 5 }, out: { html: "got 7" } },
      },
      { c: "<code>finally</code> runs last", s: { code: { hi: 7 }, out: { html: "got 7<br>done" } } },
      {
        ch: "Failure",
        c: "With <code>'x'</code>, int() fails…",
        s: { code: { hi: 1 }, in1: { o: 0 }, in2: { o: 1 }, out: { html: "" } },
      },
      {
        c: "…so <code>except</code> runs and <code>else</code> doesn't",
        s: { code: { hi: 3 }, out: { html: "bad" } },
      },
      {
        c: "and <code>finally</code> runs anyway: put cleanup there",
        q: [
          "With 'x', is <code>print('done')</code> run?",
          ["Yes", "No", "Only without except"],
          0,
          "finally runs whether the try block succeeded or not.",
        ],
        s: { code: { hi: 7 }, out: { html: "bad<br>done" } },
      },
    ],
  });

  S("8.4", {
    title: "Look before you leap, or ask forgiveness",
    actors: {
      l: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          Cm("# LBYL: check first"),
          K("if") + " 'age' " + K("in") + " person:",
          "    age = person['age']",
          K("else") + ":",
          "    age = 0",
        ],
        w: 360,
        size: 24,
      },
      e: {
        k: "code",
        x: 410,
        y: 30,
        lines: [
          Cm("# EAFP: try, then handle"),
          K("try") + ":",
          "    age = person['age']",
          K("except") + " KeyError:",
          "    age = 0",
        ],
        w: 370,
        size: 24,
      },
      l1: { k: "text", x: 40, y: 330, w: 340, html: "two lookups: <code>in</code>, then <code>[ ]</code>" },
      e1: { k: "text", x: 410, y: 330, w: 370, html: "one lookup; the rare case is handled" },
      w: {
        k: "card",
        x: 40,
        y: 480,
        html: "EAFP is the usual Python style. LBYL is fine for cheap, common checks.",
      },
    },
    steps: [
      {
        ch: "LBYL",
        c: "Look before you leap: check that the key is there, then read it",
        s: { l: { o: 1, hi: 1 } },
      },
      { c: "That means asking the dictionary twice", s: { l: { hi: 2 }, l1: { o: 1 } } },
      {
        ch: "EAFP",
        c: "Easier to ask forgiveness: just read it, and handle the KeyError if it comes",
        q: [
          "How many times does EAFP look the key up when it is there?",
          ["Once", "Twice", "Never"],
          0,
          "It reads person['age'] once; except only runs when the key is missing.",
        ],
        s: { e: { o: 1, hi: 2 } },
      },
      { c: "One lookup, and the missing case is still handled", s: { e: { hi: 4 }, e1: { o: 1 } } },
      { c: "Both are correct; pick by what reads best", s: { w: { o: 1 } } },
    ],
  });

  S("9.1", {
    title: "super().__init__ keeps the parent's setup",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("class") + " Account:",
          "    " + K("def") + " __init__(self, owner):",
          "        self.owner = owner; self.balance = 0",
          K("class") + " Savings(Account):",
          "    " + K("def") + " __init__(self, owner, rate):",
          "        super().__init__(owner)",
          "        self.rate = rate",
        ],
        size: 22,
      },
      obj: { k: "box", x: 200, y: 420, w: 400, html: "<small>Savings('Ada', 0.02)</small>&nbsp;" },
      st: { k: "text", x: 60, y: 600, w: 700, html: "Without the super() line: no owner, no balance" },
    },
    steps: [
      { c: "A new Savings object starts empty", s: { code: { o: 1, hi: 4 }, obj: { o: 1 } } },
      {
        ch: "super()",
        c: "<code>super().__init__(owner)</code> runs the parent's setup on this object",
        s: {
          code: { hi: 5 },
          obj: { html: "<small>Savings('Ada', 0.02)</small>owner = 'Ada'<br>balance = 0" },
        },
      },
      {
        c: "Then the child adds what is new",
        s: {
          code: { hi: 6 },
          obj: { html: "<small>Savings('Ada', 0.02)</small>owner = 'Ada'<br>balance = 0<br>rate = 0.02" },
        },
      },
      {
        ch: "Without it",
        c: "A child's <code>__init__</code> replaces the parent's, so forgetting super() skips the parent's setup",
        q: [
          "Without the super() line, does the object have <code>balance</code>?",
          ["No", "Yes", "Only if rate is 0"],
          0,
          "Savings.__init__ replaced Account.__init__, so the lines that set owner and balance never ran.",
        ],
        s: { code: { hi: -1 }, st: { o: 1 } },
      },
    ],
  });

  S("9.2", {
    title: "Special methods connect your class to [ ] and len()",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("class") + " Playlist:",
          "    " + K("def") + " __len__(self): " + K("return") + " len(self.songs)",
          "    " + K("def") + " __getitem__(self, i): " + K("return") + " self.songs[i]",
          "p = Playlist(); len(p); p[0]",
        ],
        size: 22,
      },
      c1: { k: "text", x: 60, y: 300, html: C("len(p)") },
      a1: { k: "arrow", x: 220, y: 320, x2: 330, y2: 320 },
      m1: { k: "box", x: 340, y: 296, html: "p.__len__()" },
      c2: { k: "text", x: 60, y: 420, html: C("p[0]") },
      a2: { k: "arrow", x: 220, y: 440, x2: 330, y2: 440 },
      m2: { k: "box", x: 340, y: 416, html: "p.__getitem__(0)" },
      n: { k: "card", x: 40, y: 560, html: "Python syntax calls the special method with the matching name." },
    },
    steps: [
      { c: "A class that stores its songs in a list", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "len()",
        c: "<code>len(p)</code> calls <code>p.__len__()</code>",
        s: { code: { hi: 1 }, c1: { o: 1 }, a1: { o: 1 }, m1: { o: 1 } },
      },
      {
        ch: "[ ]",
        c: "<code>p[0]</code> calls <code>p.__getitem__(0)</code>",
        q: [
          "What does <code>p[-1]</code> do here?",
          ["Calls __getitem__(-1), so the last song", "IndexError", "Calls __len__"],
          0,
          "It hands -1 to __getitem__, which passes it on to the inner list, so negative indexes work for free.",
        ],
        s: { code: { hi: 2 }, c2: { o: 1 }, a2: { o: 1 }, m2: { o: 1 } },
      },
      { c: "That is the whole trick behind objects that behave like containers", s: { n: { o: 1 } } },
    ],
  });

  S("9.3", {
    title: "A property runs code when you read or set it",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "@property",
          K("def") + " celsius(self): " + K("return") + " self._c",
          "@celsius.setter",
          K("def") + " celsius(self, v):",
          "    " + K("if") + " v < -273: " + K("raise") + " ValueError",
          "    self._c = v",
        ],
        size: 24,
      },
      rd: { k: "text", x: 60, y: 330, html: C("t.celsius") + " looks like an attribute…" },
      rd2: { k: "box", x: 60, y: 380, html: "…but reading it runs the getter" },
      st: { k: "text", x: 60, y: 480, html: C("t.celsius = -300") },
      bad: { k: "stamp", x: 450, y: 482, html: "ValueError" },
      ok: { k: "text", x: 60, y: 560, html: C("t.celsius = 20") + " → stored in " + C("_c") },
    },
    steps: [
      {
        ch: "Getter",
        c: "<code>@property</code> turns a method into something you read like an attribute",
        s: { code: { o: 1, hi: 1 }, rd: { o: 1 }, rd2: { o: 1 } },
      },
      {
        ch: "Setter",
        c: "The setter runs on assignment, so it can check the value",
        s: { code: { hi: 4 }, st: { o: 1 } },
      },
      {
        c: "An impossible value is refused",
        q: [
          "What happens with <code>t.celsius = -300</code>?",
          ["ValueError", "It is stored", "It becomes -273"],
          0,
          "The setter checks the value and raises before storing it.",
        ],
        s: { bad: { o: 1 } },
      },
      {
        c: "A valid value is stored, and callers never see the difference from a plain attribute",
        s: { code: { hi: 5 }, ok: { o: 1 } },
      },
    ],
  });

  S("9.4", {
    title: "for uses iter() and next()",
    actors: {
      code: { k: "code", x: 40, y: 30, lines: ["it = iter([10, 20])", "next(it)", "next(it)", "next(it)"] },
      row: { k: "row", x: 80, y: 300, cells: ["10", "20"] },
      ptr: { k: "arrow", x: 116, y: 440, x2: 116, y2: 385 },
      pl: { k: "lbl", x: 140, y: 420, html: "the iterator's place" },
      r: { k: "val", x: 480, y: 290, html: "10", w: 130, h: 80 },
      st: { k: "stamp", x: 400, y: 460, html: "StopIteration" },
      note: {
        k: "text",
        x: 60,
        y: 580,
        w: 700,
        html: "A <code>for</code> loop does exactly this, and stops quietly at StopIteration.",
      },
    },
    steps: [
      {
        c: "<code>iter()</code> makes an iterator: it remembers where it is",
        s: { code: { o: 1, hi: 0 }, row: { o: 1 }, ptr: { o: 1 }, pl: { o: 1 } },
      },
      {
        ch: "next()",
        c: "<code>next()</code> hands out the next value and moves on",
        s: { code: { hi: 1 }, row: { hot: 0 }, r: { o: 1 }, ptr: { x: 188, x2: 188 }, pl: { x: 212 } },
      },
      {
        c: "Again: 20",
        s: { code: { hi: 2 }, row: { hot: 1 }, r: { html: "20" }, ptr: { x: 260, x2: 260 }, pl: { x: 284 } },
      },
      {
        ch: "The end",
        c: "Nothing is left, so <code>next</code> raises StopIteration",
        q: [
          "What does a third <code>next(it)</code> do?",
          ["Raises StopIteration", "Returns 10 again", "Returns None"],
          0,
          "An iterator is used up after one pass.",
        ],
        s: { code: { hi: 3 }, row: { hot: null }, r: { o: 0 }, st: { o: 1 } },
      },
      { c: "That is how every for loop works underneath", s: { note: { o: 1 } } },
    ],
  });

  S("9.5", {
    title: "yield pauses a function between values",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " countdown(n):",
          "    " + K("while") + " n > 0:",
          "        " + K("yield") + " n",
          "        n -= 1",
          "g = countdown(3)",
        ],
        size: 25,
        w: 420,
      },
      zz: { k: "lbl", x: 470, y: 120, html: "paused here" },
      out: { k: "row", x: 80, y: 380, cells: [] },
      nl: {
        k: "text",
        x: 80,
        y: 480,
        w: 700,
        html: "Each <code>next(g)</code> resumes the function until the next <code>yield</code>.",
      },
      lz: { k: "card", x: 40, y: 580, html: "Nothing runs until a value is asked for: generators are lazy." },
    },
    steps: [
      {
        c: "Calling <code>countdown(3)</code> doesn't run the body yet; it makes a generator",
        s: { code: { o: 1, hi: 4 }, out: { o: 1 } },
      },
      {
        ch: "First next()",
        c: "<code>next(g)</code> runs until <code>yield n</code>, hands out 3 and pauses",
        s: { code: { hi: 2 }, zz: { o: 1 }, out: { cells: ["3"] } },
      },
      {
        c: "The next call resumes after the yield: n becomes 2, and the loop yields again",
        q: [
          "What does the second <code>next(g)</code> give?",
          ["2", "3", "1"],
          0,
          "It carries on from where it paused, with n -= 1, then yields 2.",
        ],
        s: { code: { hi: 3 }, out: { cells: ["3", "2"] } },
      },
      {
        c: "…and 1. After that the loop ends and the generator is finished",
        s: { code: { hi: 2 }, out: { cells: ["3", "2", "1"] }, nl: { o: 1 } },
      },
      {
        ch: "Lazy",
        c: "Because it pauses, a generator can even loop forever safely",
        s: { lz: { o: 1 }, zz: { o: 0 } },
      },
    ],
  });

  S("9.6", {
    title: "Backtracking: place, check, undo",
    actors: {
      b: { k: "row", x: 200, y: 120, cells: ["", "", "", ""] },
      b2: { k: "row", x: 200, y: 198, cells: ["", "", "", ""] },
      b3: { k: "row", x: 200, y: 276, cells: ["", "", "", ""] },
      b4: { k: "row", x: 200, y: 354, cells: ["", "", "", ""] },
      rl: { k: "lbl", x: 40, y: 50, html: "4 queens: one per row, none attacking" },
      msg: { k: "text", x: 60, y: 470, w: 700, html: "" },
      sol: { k: "card", x: 40, y: 590, html: "Found one: columns (1, 3, 0, 2)" },
    },
    steps: [
      {
        c: "Place a queen in row 0, column 0",
        s: { rl: { o: 1 }, b: { o: 1, cells: ["♛", "", "", ""] }, b2: { o: 1 }, b3: { o: 1 }, b4: { o: 1 } },
      },
      { c: "Row 1: columns 0 and 1 are attacked, so try column 2", s: { b2: { cells: ["", "", "♛", ""] } } },
      {
        ch: "Dead end",
        c: "Row 2: every column is attacked. This branch fails",
        s: {
          b3: { cells: ["×", "×", "×", "×"] },
          msg: { o: 1, html: "No safe square: <b>undo</b> the last choice and try the next one" },
        },
      },
      {
        ch: "Undo",
        c: "Backtracking abandons a branch as soon as it fails, and tries the next choice",
        q: [
          "What happens after a row has no safe square?",
          ["Go back and move the previous queen", "Start the whole board again", "Place it anyway"],
          0,
          "Backtracking only undoes the most recent choice, not everything.",
        ],
        s: { b3: { cells: ["", "", "", ""] }, b2: { cells: ["", "", "", "♛"] } },
      },
      {
        c: "Keep going the same way, and a full solution appears",
        s: {
          b: { cells: ["", "♛", "", ""] },
          b2: { cells: ["", "", "", "♛"] },
          b3: { cells: ["♛", "", "", ""] },
          b4: { cells: ["", "", "♛", ""] },
          msg: { html: "Each row placed, each checked against the queens above" },
          sol: { o: 1 },
        },
      },
    ],
  });

  S("10.1", {
    title: "A module runs once; __name__ tells it why",
    actors: {
      m: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          Cm("# tools.py"),
          K("def") + " double(x): " + K("return") + " x * 2",
          K("if") + " __name__ == '__main__':",
          "    print(double(21))",
        ],
        size: 24,
      },
      run: { k: "box", x: 60, y: 300, w: 320, html: "<small>python tools.py</small>__name__ is '__main__'" },
      imp: { k: "box", x: 420, y: 300, w: 320, html: "<small>import tools</small>__name__ is 'tools'" },
      o1: { k: "out", x: 60, y: 440, html: "42" },
      o2: {
        k: "text",
        x: 420,
        y: 440,
        w: 330,
        html: "nothing printed; <code>tools.double</code> is ready to use",
      },
      once: { k: "card", x: 40, y: 580, html: "Importing a module runs it once; a second import reuses it." },
    },
    steps: [
      { c: "A module is just a .py file", s: { m: { o: 1, hi: 1 } } },
      {
        ch: "Run it",
        c: "Run the file directly and <code>__name__</code> is <code>'__main__'</code>, so the test code runs",
        s: { m: { hi: 3 }, run: { o: 1 }, o1: { o: 1 } },
      },
      {
        ch: "Import it",
        c: "Import it from another file and <code>__name__</code> is the module's name, so that block is skipped",
        q: [
          "Does <code>import tools</code> print 42?",
          ["No", "Yes", "Only the first time"],
          0,
          "__name__ is 'tools' when imported, so the if block is skipped.",
        ],
        s: { m: { hi: 2 }, imp: { o: 1 }, o2: { o: 1 } },
      },
      { c: "One file, two uses: a program and a library", s: { once: { o: 1 } } },
    ],
  });

  S("10.2", {
    title: "Exploring a module from the prompt",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [K("import") + " math", "dir(math)", "help(math.floor)", "math.__file__"],
      },
      d: {
        k: "box",
        x: 60,
        y: 300,
        w: 680,
        html: "<small>dir: the names inside</small>'ceil', 'floor', 'pi', 'sqrt', …",
      },
      h: {
        k: "box",
        x: 60,
        y: 420,
        w: 680,
        html: "<small>help: the docstring</small>floor(x, /) Return the floor of x as an Integral.",
      },
      f: {
        k: "box",
        x: 60,
        y: 540,
        w: 680,
        html: "<small>__file__: where the source lives (for modules written in Python)</small>…/lib/python3/…",
      },
    },
    steps: [
      { c: "Any module can be explored from the prompt", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "dir",
        c: "<code>dir</code> lists the names a module holds",
        s: { code: { hi: 1 }, d: { o: 1 } },
      },
      {
        ch: "help",
        c: "<code>help</code> shows the documentation for one of them",
        s: { code: { hi: 2 }, h: { o: 1 } },
      },
      {
        ch: "__file__",
        c: "<code>__file__</code> shows where a module's source file is, so you can read how it is written",
        s: { code: { hi: 3 }, f: { o: 1 } },
      },
    ],
  });

  S("10.3", {
    title: "sys.argv: the words typed after the program",
    actors: {
      cmd: { k: "text", x: 40, y: 50, html: C("$ python greet.py Ada 3") },
      row: { k: "row", x: 120, y: 200, cells: [] },
      a0: { k: "box", x: 60, y: 200, html: "'greet.py'" },
      a1: { k: "box", x: 300, y: 200, html: "'Ada'" },
      a2: { k: "box", x: 460, y: 200, html: "'3'" },
      ix: {
        k: "text",
        x: 60,
        y: 290,
        html:
          C("argv[0]") + " &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; " + C("argv[1]") + " &nbsp; " + C("argv[2]"),
        size: 26,
      },
      s: {
        k: "text",
        x: 60,
        y: 400,
        w: 700,
        html: "Every argument is a <b>string</b>: <code>int(sys.argv[2])</code> before doing arithmetic",
      },
      p: {
        k: "text",
        x: 60,
        y: 520,
        w: 700,
        html: C("Path('data') / 'notes.txt'") + " builds a path that works on every system",
      },
    },
    steps: [
      { c: "Words after the program's name on the command line…", s: { cmd: { o: 1 } } },
      {
        ch: "argv",
        c: "…arrive in the list <code>sys.argv</code>; item 0 is the script itself",
        s: { a0: { o: 1 }, a1: { o: 1 }, a2: { o: 1 }, ix: { o: 1 } },
      },
      {
        c: "They are always strings",
        q: [
          "What type is <code>sys.argv[2]</code>?",
          ["str", "int", "float"],
          0,
          "The command line is text, so every argument is a string until you convert it.",
        ],
        s: { s: { o: 1 }, a2: { cls: "lo" } },
      },
      {
        ch: "Paths",
        c: "For file names, <code>pathlib.Path</code> joins folders with <code>/</code> safely",
        s: { p: { o: 1 } },
      },
    ],
  });

  S("10.4", {
    title: "Sets keep one of each and compare fast",
    actors: {
      code: { k: "code", x: 40, y: 30, lines: ["a = {1, 2, 3, 3}", "b = {3, 4}", "a | b, a & b, a - b"] },
      sa: { k: "row", x: 80, y: 260, cells: ["1", "2", "3"] },
      la: { k: "lbl", x: 80, y: 230, html: "a: the extra 3 is dropped" },
      sb: { k: "row", x: 480, y: 260, cells: ["3", "4"] },
      lb: { k: "lbl", x: 480, y: 230, html: "b" },
      u: { k: "text", x: 80, y: 400, html: C("a | b") + " = " + C("{1, 2, 3, 4}") + " &nbsp; all of both" },
      i: { k: "text", x: 80, y: 470, html: C("a & b") + " = " + C("{3}") + " &nbsp; in both" },
      d: { k: "text", x: 80, y: 540, html: C("a - b") + " = " + C("{1, 2}") + " &nbsp; in a, not b" },
      q: { k: "text", x: 80, y: 630, html: C("3 in a") + " is fast even for huge sets" },
    },
    steps: [
      {
        c: "A set keeps each item once",
        q: [
          "How many items are in <code>{1, 2, 3, 3}</code>?",
          ["3", "4", "2"],
          0,
          "Duplicates are dropped: a set holds unique items.",
        ],
        s: { code: { o: 1, hi: 0 } },
      },
      { c: "So the duplicate disappears", s: { sa: { o: 1 }, la: { o: 1 } } },
      {
        ch: "Operations",
        c: "Sets combine like in maths: union, intersection, difference",
        s: {
          code: { hi: 2 },
          sb: { o: 1 },
          lb: { o: 1 },
          u: { o: 1 },
          i: { o: 1 },
          d: { o: 1 },
          sa: { hot: 2 },
        },
      },
      {
        ch: "Membership",
        c: "And <code>in</code> is fast, which is why sets are used for lookups",
        s: { q: { o: 1 } },
      },
    ],
  });

  S("10.5", {
    title: "Python data to JSON text and back",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("import") + " json",
          "text = json.dumps({'tea': 3, 'ok': True})",
          "data = json.loads(text)",
        ],
        size: 25,
      },
      py: { k: "box", x: 60, y: 260, w: 300, html: "<small>Python dict</small>{'tea': 3, 'ok': True}" },
      js: {
        k: "box",
        x: 440,
        y: 260,
        w: 320,
        html: '<small>JSON text (a str)</small>\'{"tea": 3, "ok": true}\'',
        cls: "lo",
      },
      a1: { k: "arrow", x: 365, y: 300, x2: 435, y2: 300 },
      a2: { k: "arrow", x: 435, y: 360, x2: 365, y2: 360 },
      l1: { k: "lbl", x: 350, y: 220, html: "dumps" },
      l2: { k: "lbl", x: 350, y: 380, html: "loads" },
      n: {
        k: "text",
        x: 60,
        y: 480,
        w: 700,
        html: "JSON writes <code>true</code>, double quotes only: text any program can read",
      },
      r: {
        k: "text",
        x: 60,
        y: 580,
        w: 700,
        html: C("random.seed(1)") + " makes random numbers repeat run after run",
      },
    },
    steps: [
      { c: "A dictionary lives in your program's memory", s: { code: { o: 1, hi: 0 }, py: { o: 1 } } },
      {
        ch: "dumps",
        c: "<code>json.dumps</code> turns it into JSON text you can save or send",
        s: { code: { hi: 1 }, js: { o: 1 }, a1: { o: 1 }, l1: { o: 1 }, n: { o: 1 } },
      },
      {
        ch: "loads",
        c: "<code>json.loads</code> turns the text back into Python data",
        q: [
          "What type does <code>json.dumps</code> return?",
          ["str", "dict", "bytes"],
          0,
          "dumps gives text, a str; loads goes from text back to Python objects.",
        ],
        s: { code: { hi: 2 }, a2: { o: 1 }, l2: { o: 1 } },
      },
      {
        ch: "random",
        c: "In the same lesson: seed the random module to get the same sequence every run",
        s: { r: { o: 1 } },
      },
    ],
  });

  S("10.6", {
    title: "A regular expression describes the shape of text",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("import") + " re",
          "re.findall(r'\\d+', 'Room 12, floor 3')",
          "m = re.search(r'(\\w+)@(\\w+)', 'mail ada@home now')",
          "m.group(1)",
        ],
        size: 23,
      },
      t: { k: "row", x: 40, y: 280, cells: ["R", "o", "o", "m", "␣", "1", "2", ",", "␣", "3"] },
      p: { k: "text", x: 40, y: 380, html: C("\\d+") + " = one or more digits" },
      r: { k: "val", x: 480, y: 360, html: "['12', '3']", w: 290, h: 80 },
      g: {
        k: "text",
        x: 40,
        y: 500,
        w: 720,
        html:
          "groups ( ) capture parts: " +
          C("(\\w+)") +
          "@" +
          C("(\\w+)") +
          " → " +
          C("'ada'") +
          ", " +
          C("'home'"),
      },
      r2: { k: "val", x: 40, y: 590, html: "'ada'", w: 170, h: 80 },
    },
    steps: [
      {
        c: "A pattern describes what you are looking for, not the exact text",
        s: { code: { o: 1, hi: 1 }, t: { o: 1 }, p: { o: 1 } },
      },
      {
        ch: "findall",
        c: "<code>findall</code> scans and collects every match",
        q: [
          "What does <code>re.findall(r'\\d+', 'Room 12, floor 3')</code> give?",
          ["['12', '3']", "['1', '2', '3']", "12"],
          0,
          "+ means one or more, so 12 is one match and 3 another. Results are strings.",
        ],
        s: { t: { hot: [5, 6, 9] }, r: { o: 1 } },
      },
      {
        ch: "Groups",
        c: "Brackets capture pieces of a match",
        s: { code: { hi: 2 }, t: { hot: null }, g: { o: 1 } },
      },
      { c: "<code>m.group(1)</code> is the first captured piece", s: { code: { hi: 3 }, r2: { o: 1 } } },
    ],
  });

  S("10.7", {
    title: "Counter and defaultdict replace hand-written loops",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("from") + " collections " + K("import") + " Counter, defaultdict",
          "Counter('banana')",
          "groups = defaultdict(list)",
          "groups['b'].append('bee')",
        ],
        size: 24,
      },
      c: { k: "box", x: 60, y: 280, w: 420, html: "<small>Counter</small>{'a': 3, 'n': 2, 'b': 1}" },
      cm: { k: "text", x: 500, y: 300, w: 280, html: ".most_common(1) → [('a', 3)]", size: 24 },
      d: { k: "box", x: 60, y: 440, w: 420, html: "<small>defaultdict(list)</small>{'b': ['bee']}" },
      dn: {
        k: "text",
        x: 60,
        y: 560,
        w: 700,
        html: "A missing key gets a fresh empty list first, so <code>append</code> just works",
      },
    },
    steps: [
      {
        ch: "Counter",
        c: "<code>Counter</code> counts things in one call",
        s: { code: { o: 1, hi: 1 }, c: { o: 1 } },
      },
      {
        c: "…and can give the most common ones",
        q: [
          "Which letter is most common in 'banana'?",
          ["a", "n", "b"],
          0,
          "a appears 3 times, n twice and b once.",
        ],
        s: { cm: { o: 1 } },
      },
      {
        ch: "defaultdict",
        c: "<code>defaultdict(list)</code> builds a default value for any missing key",
        s: { code: { hi: 3 }, d: { o: 1 }, dn: { o: 1 } },
      },
    ],
  });

  S("11.1", {
    title: "Open a file in the right mode",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "f = open('log.txt', 'w', encoding='utf-8')",
          "f.write('first\\n')",
          "f.close()",
          "f = open('log.txt', 'a', encoding='utf-8')",
        ],
        size: 23,
      },
      file: { k: "box", x: 200, y: 300, w: 400, html: "<small>log.txt</small>old line" },
      w: { k: "text", x: 60, y: 460, w: 700, html: "<b>'w'</b> empties the file as soon as it opens" },
      a: { k: "text", x: 60, y: 540, w: 700, html: "<b>'a'</b> keeps what is there and adds to the end" },
      r: { k: "text", x: 60, y: 620, html: "<b>'r'</b> (the default) only reads" },
    },
    steps: [
      { c: "A file already holds a line", s: { code: { o: 1 }, file: { o: 1 } } },
      {
        ch: "w",
        c: "Opening with <code>'w'</code> wipes it, before anything is written",
        q: [
          "After <code>open('log.txt', 'w')</code>, is 'old line' still there?",
          ["No, the file is empty", "Yes", "Only until close()"],
          0,
          "'w' truncates the file the moment it is opened.",
        ],
        s: { code: { hi: 0 } },
      },
      { c: "So it really is empty now", s: { file: { html: "<small>log.txt</small>(empty)" }, w: { o: 1 } } },
      {
        c: "<code>write</code> adds exactly the text you give it, newline included",
        s: { code: { hi: 1 }, file: { html: "<small>log.txt</small>first" } },
      },
      {
        ch: "a",
        c: "Opening with <code>'a'</code> appends: later writes go after what is there",
        s: { code: { hi: 3 }, a: { o: 1 }, r: { o: 1 } },
      },
    ],
  });

  S("11.2", {
    title: "with closes the file for you",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("with") + " open('notes.txt', encoding='utf-8') " + K("as") + " f:",
          "    first = f.readline()",
          "    rest = f.readlines()",
          "print(f.closed)",
        ],
        size: 24,
      },
      st: { k: "box", x: 60, y: 300, html: "<small>file</small>open" },
      l1: { k: "text", x: 300, y: 310, html: C("'line one\\n'") },
      l1n: { k: "lbl", x: 300, y: 360, html: "keeps the \\n: strip() it" },
      out: { k: "out", x: 60, y: 480, html: "" },
    },
    steps: [
      {
        c: "<code>with</code> opens the file for the indented block",
        s: { code: { o: 1, hi: 0 }, st: { o: 1 } },
      },
      {
        ch: "Lines",
        c: "<code>readline</code> gives one line, newline included",
        s: { code: { hi: 1 }, l1: { o: 1 }, l1n: { o: 1 } },
      },
      {
        ch: "Closing",
        c: "When the block ends, the file is closed automatically, even after an error",
        q: [
          "After the with block, is the file closed?",
          ["Yes", "No, call close()", "Only if no error"],
          0,
          "with always closes it when the block is left, error or not.",
        ],
        s: {
          code: { hi: 3 },
          st: { html: "<small>file</small>closed", cls: "dim" },
          out: { o: 1, html: "True" },
        },
      },
    ],
  });

  S("11.3", {
    title: "for line in f reads one line at a time",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("with") + " open('big.log', encoding='utf-8') " + K("as") + " f:",
          "    " + K("for") + " line " + K("in") + " f:",
          "        " + K("if") + " 'ERROR' " + K("in") + " line: count += 1",
        ],
        size: 23,
      },
      file: { k: "row", x: 60, y: 280, cells: ["L1", "L2", "L3", "L4", "…"] },
      mem: { k: "box", x: 60, y: 420, html: "<small>in memory</small>one line" },
      n: {
        k: "text",
        x: 60,
        y: 560,
        w: 700,
        html: "Works for a file of any size. <code>read()</code> would load it all at once.",
      },
    },
    steps: [
      { c: "A file can be huge", s: { code: { o: 1, hi: 0 }, file: { o: 1 } } },
      {
        ch: "Lazy",
        c: "<code>for line in f</code> reads the next line only when the loop needs it",
        s: { code: { hi: 1 }, file: { hot: 0 }, mem: { o: 1 } },
      },
      { c: "…then the next", s: { code: { hi: 2 }, file: { hot: 1 } } },
      {
        c: "Only one line is in memory at a time",
        q: [
          "Roughly how much of the file is in memory during the loop?",
          ["One line", "The whole file", "Half"],
          0,
          "Iterating over a file object reads line by line.",
        ],
        s: { file: { hot: 2 }, n: { o: 1 } },
      },
    ],
  });
  S("12.1", {
    title: "Build the window, then hand over to mainloop",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "root = tk.Tk()",
          "tk.Label(root, text='Hi').pack()",
          "tk.Button(root, text='Go', command=go).pack()",
          "root.mainloop()",
        ],
        size: 24,
      },
      win: { k: "box", x: 200, y: 280, w: 400, html: "<small>window</small>&nbsp;" },
      ml: {
        k: "text",
        x: 60,
        y: 520,
        w: 700,
        html: "<code>mainloop()</code> waits for clicks and calls your functions. Code after it runs only when the window closes.",
      },
      cmd: { k: "lbl", x: 200, y: 460, html: "command=go: no brackets, Tk calls it later" },
    },
    steps: [
      { c: "<code>Tk()</code> makes the main window", s: { code: { o: 1, hi: 0 }, win: { o: 1 } } },
      {
        ch: "Widgets",
        c: "Each widget is created, then placed with <code>pack</code>",
        s: { code: { hi: 1 }, win: { html: "<small>window</small>Hi" } },
      },
      {
        c: "A button gets the function to call, without brackets",
        q: [
          "Why <code>command=go</code> and not <code>command=go()</code>?",
          ["go() would run now and pass its result", "Both are the same", "Brackets are a syntax error"],
          0,
          "Tk needs the function itself, to call when the button is clicked.",
        ],
        s: { code: { hi: 2 }, win: { html: "<small>window</small>Hi<br>[ Go ]" }, cmd: { o: 1 } },
      },
      {
        ch: "mainloop",
        c: "<code>mainloop()</code> comes last and keeps the window alive",
        s: { code: { hi: 3 }, ml: { o: 1 } },
      },
    ],
  });

  S("12.2", {
    title: "Events call your handlers",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " on_key(event):",
          "    print(event.keysym)",
          "text.bind('<Key>', on_key)",
          "text.get('1.0', 'end-1c')",
        ],
        size: 25,
      },
      k: { k: "chip", x: 60, y: 300, html: "key a pressed" },
      ar: { k: "arrow", x: 330, y: 330, x2: 440, y2: 330 },
      h: { k: "box", x: 450, y: 300, html: "on_key(event)" },
      out: { k: "out", x: 60, y: 420, html: "" },
      pos: {
        k: "text",
        x: 60,
        y: 540,
        w: 700,
        html:
          "Text positions: " +
          C("'1.0'") +
          " is line 1, column 0; " +
          C("'end-1c'") +
          " skips the final newline",
      },
    },
    steps: [
      { c: "<code>bind</code> connects an event to a function", s: { code: { o: 1, hi: 2 } } },
      {
        ch: "An event",
        c: "When a key is pressed, Tk calls the handler with an event object",
        s: { k: { o: 1 }, ar: { o: 1 }, h: { o: 1 }, code: { hi: 0 } },
      },
      { c: "The event says which key it was", s: { code: { hi: 1 }, out: { o: 1, html: "a" } } },
      { ch: "Positions", c: "Reading text uses line.column strings", s: { code: { hi: 3 }, pos: { o: 1 } } },
    ],
  });

  S("13.1", {
    title: "Values go through ? placeholders",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "conn = sqlite3.connect('shop.db')",
          "conn.execute('INSERT INTO items VALUES (?, ?)',",
          "             (name, price))",
          "conn.commit()",
        ],
        size: 23,
      },
      sql: {
        k: "text",
        x: 60,
        y: 260,
        html: C("INSERT INTO items VALUES (") + '<b class="an-l">?</b>, <b class="an-l">?</b>' + C(")"),
      },
      v: { k: "chip", x: 160, y: 360, html: '("Bob\'s tea", 3.5)' },
      safe: {
        k: "text",
        x: 60,
        y: 470,
        w: 700,
        html: "The database fills the gaps itself, so a quote in a name can't break or attack the SQL",
      },
      c: { k: "card", x: 40, y: 590, html: "commit() saves the change to the file." },
    },
    steps: [
      { c: "Connect to a database file (it is created if needed)", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "Placeholders",
        c: "The SQL has <code>?</code> where values go",
        s: { code: { hi: 1 }, sql: { o: 1 } },
      },
      {
        c: "The values travel separately, as a tuple",
        q: [
          "Why not build the SQL with an f-string?",
          [
            "Quotes in data could break it or inject SQL",
            "f-strings are slower",
            "SQLite can't read f-strings",
          ],
          0,
          "Placeholders keep data apart from the SQL command, which prevents SQL injection.",
        ],
        s: { code: { hi: 2 }, v: { o: 1 }, safe: { o: 1 } },
      },
      { ch: "commit", c: "Changes are saved when you commit", s: { code: { hi: 3 }, c: { o: 1 } } },
    ],
  });

  S("13.2", {
    title: "GROUP BY answers per-category questions",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "SELECT category, COUNT(*), AVG(price)",
          "FROM items GROUP BY category",
          "ORDER BY COUNT(*) DESC LIMIT 2",
        ],
        size: 24,
      },
      r1: { k: "row", x: 60, y: 250, cells: ["tea", "tea", "jam", "tea", "jam", "pie"] },
      g1: { k: "box", x: 60, y: 380, html: "<small>tea</small>3 rows" },
      g2: { k: "box", x: 260, y: 380, html: "<small>jam</small>2 rows" },
      g3: { k: "box", x: 460, y: 380, html: "<small>pie</small>1 row" },
      res: {
        k: "text",
        x: 60,
        y: 530,
        w: 700,
        html: "one result row per group: " + C("('tea', 3, …), ('jam', 2, …)"),
      },
    },
    steps: [
      { c: "Rows of items, each with a category", s: { code: { o: 1, hi: -1 }, r1: { o: 1 } } },
      {
        ch: "GROUP BY",
        c: "<code>GROUP BY</code> collects rows with the same category",
        s: { code: { hi: 1 }, g1: { o: 1 }, g2: { o: 1 }, g3: { o: 1 } },
      },
      { c: "<code>COUNT</code> and <code>AVG</code> are worked out per group", s: { code: { hi: 0 } } },
      {
        ch: "Top n",
        c: "<code>ORDER BY … DESC LIMIT 2</code> keeps the two biggest groups",
        q: [
          "Which group is left out?",
          ["pie", "jam", "tea"],
          0,
          "Sorted by count, descending: tea 3, jam 2, pie 1. LIMIT 2 keeps the first two.",
        ],
        s: { code: { hi: 2 }, g3: { o: 0.3 }, res: { o: 1 } },
      },
    ],
  });

  S("14.1", {
    title: "A socket conversation: bind, listen, accept, connect",
    actors: {
      sv: { k: "box", x: 30, y: 60, w: 340, html: "<small>server</small>bind(addr)" },
      cl: { k: "box", x: 400, y: 60, w: 370, html: "<small>client</small>&nbsp;" },
      l: { k: "lbl", x: 40, y: 170, html: "listen(), then accept() waits" },
      ad: { k: "text", x: 30, y: 10, html: C("addr = ('127.0.0.1', 5000)"), size: 24 },
      c: { k: "arrow", x: 418, y: 120, x2: 384, y2: 120 },
      m: { k: "chip", x: 470, y: 280, html: "b'hello'" },
      ml: { k: "lbl", x: 470, y: 250, html: "bytes travel" },
      e: {
        k: "text",
        x: 60,
        y: 420,
        w: 700,
        html:
          "Encode text before sending, decode after receiving: " +
          C("'hello'.encode()") +
          " / " +
          C("data.decode()"),
      },
      r: { k: "chip", x: 100, y: 560, html: "b'HELLO'", cls: "lo" },
    },
    steps: [
      { c: "The server claims an address and port on this computer", s: { sv: { o: 1 }, ad: { o: 1 } } },
      { c: "It listens, and <code>accept()</code> waits for a client", s: { l: { o: 1 } } },
      {
        ch: "Connect",
        c: "The client connects to the same address and port",
        s: { cl: { o: 1, html: "<small>client</small>connect(addr)" }, c: { o: 1 } },
      },
      {
        ch: "Bytes",
        c: "Data travels as bytes, not text",
        q: [
          "What must you do before <code>send</code>ing a str?",
          ["Encode it to bytes", "Nothing", "Convert it to int"],
          0,
          "Sockets carry bytes; 'hello'.encode() makes them.",
        ],
        s: { m: { o: 1 }, ml: { o: 1 }, e: { o: 1 } },
      },
      {
        c: "The server answers the same way; both sides agreed on what the messages mean",
        s: { m: { x: 140, y: 280 }, r: { o: 1 } },
      },
    ],
  });

  S("14.2", {
    title: "An HTTP request and its response",
    actors: {
      req: {
        k: "box",
        x: 60,
        y: 60,
        w: 680,
        html: "<small>request</small>GET https://example.com/data.json",
      },
      res: {
        k: "box",
        x: 60,
        y: 220,
        w: 680,
        html: "<small>response</small>200 OK · headers · body (bytes)",
      },
      code: {
        k: "code",
        x: 40,
        y: 380,
        lines: [
          K("with") + " urlopen(url, timeout=10) " + K("as") + " r:",
          "    text = r.read().decode('utf-8')",
        ],
        size: 24,
      },
      err: {
        k: "text",
        x: 60,
        y: 560,
        w: 700,
        html: "A 404 raises <code>HTTPError</code>; no connection raises <code>URLError</code>",
      },
    },
    steps: [
      { c: "A request names a method and a URL", s: { req: { o: 1 } } },
      { c: "The response has a status, headers and a body", s: { res: { o: 1 } } },
      {
        ch: "urlopen",
        c: "<code>urlopen</code> does both; <code>read()</code> gives bytes to decode",
        q: [
          "What does <code>r.read()</code> return?",
          ["bytes", "str", "a dict"],
          0,
          "The body arrives as bytes; decode it to get text.",
        ],
        s: { code: { o: 1, hi: 1 } },
      },
      { ch: "Errors", c: "Handle the two kinds of failure separately", s: { err: { o: 1 } } },
    ],
  });

  S("14.3", {
    title: "One at a time, or many at once",
    actors: {
      one: { k: "lbl", x: 60, y: 40, html: "one at a time" },
      a: { k: "box", x: 60, y: 80, html: "client A" },
      b: { k: "box", x: 260, y: 80, html: "client B", cls: "dim" },
      c: { k: "box", x: 460, y: 80, html: "client C", cls: "dim" },
      w: { k: "lbl", x: 260, y: 160, html: "waiting…" },
      many: { k: "lbl", x: 60, y: 300, html: "threads: each client served at once" },
      a2: { k: "box", x: 60, y: 340, html: "client A" },
      b2: { k: "box", x: 260, y: 340, html: "client B" },
      c2: { k: "box", x: 460, y: 340, html: "client C" },
      n: {
        k: "text",
        x: 60,
        y: 500,
        w: 700,
        html: "<code>ThreadingTCPServer</code> gives each client a thread; <code>async</code> / <code>await</code> lets one thread juggle many waiting clients",
      },
    },
    steps: [
      {
        c: "A simple server handles one client at a time",
        s: { one: { o: 1 }, a: { o: 1 }, b: { o: 1 }, c: { o: 1 } },
      },
      { c: "Everyone else waits, even if A is slow", s: { w: { o: 1 } } },
      {
        ch: "Concurrent",
        c: "A threading server serves them all at once",
        q: [
          "With a threading server, does client B wait for A to finish?",
          ["No", "Yes", "Only on Windows"],
          0,
          "Each client gets its own thread, so they are served side by side.",
        ],
        s: { many: { o: 1 }, a2: { o: 1 }, b2: { o: 1 }, c2: { o: 1 } },
      },
      { c: "async does the same for clients that mostly wait", s: { n: { o: 1 } } },
    ],
  });

  S("15.1", {
    title: "A parser walks the HTML and calls your methods",
    actors: {
      h: { k: "text", x: 60, y: 60, html: C("&lt;li&gt;tea&lt;/li&gt;&lt;li&gt;jam&lt;/li&gt;") },
      s1: { k: "box", x: 60, y: 180, html: "handle_starttag('li')" },
      s2: { k: "box", x: 60, y: 260, html: "handle_data('tea')" },
      s3: { k: "box", x: 60, y: 340, html: "handle_endtag('li')" },
      st: {
        k: "text",
        x: 420,
        y: 260,
        w: 340,
        html: "a flag like <code>self.in_li</code> remembers where you are",
      },
      out: { k: "val", x: 60, y: 470, html: "['tea', 'jam']", w: 360, h: 80 },
      bs: {
        k: "text",
        x: 60,
        y: 600,
        w: 700,
        html: "Beautiful Soup: " + C("soup.select('li')") + " finds them in one call",
      },
    },
    steps: [
      { c: "HTML is text meant for browsers", s: { h: { o: 1 } } },
      { ch: "Events", c: "HTMLParser calls one method per tag and per piece of text", s: { s1: { o: 1 } } },
      { c: "…the text inside…", s: { s2: { o: 1 }, st: { o: 1 } } },
      { c: "…and the closing tag", s: { s3: { o: 1 } } },
      {
        c: "Collecting the text while inside an li gives the items",
        q: [
          "Which method receives 'tea'?",
          ["handle_data", "handle_starttag", "handle_endtag"],
          0,
          "Text between tags goes to handle_data.",
        ],
        s: { out: { o: 1 }, bs: { o: 1 } },
      },
    ],
  });

  S("15.2", {
    title: "Flask maps a URL to a function",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "@app.route('/hello/&lt;name&gt;')",
          K("def") + " hello(name):",
          "    " + K("return") + " render_template('hi.html', name=name)",
        ],
        size: 24,
      },
      u: { k: "chip", x: 60, y: 260, html: "GET /hello/Ada" },
      a: { k: "arrow", x: 380, y: 290, x2: 460, y2: 290 },
      f: { k: "box", x: 470, y: 260, html: "hello('Ada')" },
      t: { k: "text", x: 60, y: 400, html: C("&lt;h1&gt;Hi {{ name }}&lt;/h1&gt;") },
      r: { k: "val", x: 60, y: 490, html: "Hi Ada", w: 200, h: 80 },
      esc: {
        k: "text",
        x: 60,
        y: 610,
        w: 700,
        html: "Templates escape values, so a name like &lt;script&gt; is shown, not run",
      },
    },
    steps: [
      { c: "A route says which URL runs which function", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "Request",
        c: "A request for <code>/hello/Ada</code> calls <code>hello</code> with name='Ada'",
        s: { u: { o: 1 }, a: { o: 1 }, f: { o: 1 }, code: { hi: 1 } },
      },
      {
        ch: "Template",
        c: "The template fills <code>{{ name }}</code>",
        s: { code: { hi: 2 }, t: { o: 1 }, r: { o: 1 } },
      },
      {
        c: "…escaping it for safety",
        q: [
          "What does the page show for the name <code>&lt;b&gt;x&lt;/b&gt;</code>?",
          ["The tags as text", "x in bold", "An error"],
          0,
          "Values put into templates are escaped, so HTML in data is displayed, not interpreted.",
        ],
        s: { esc: { o: 1 } },
      },
    ],
  });

  S("15.3", {
    title: "Calling a web service",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "r = requests.get(url, params={'q': 'tea'},",
          "                 timeout=10)",
          "r.raise_for_status()",
          "data = r.json()",
        ],
        size: 23,
      },
      u: { k: "text", x: 60, y: 260, html: C("…/search?q=tea") },
      ul: { k: "lbl", x: 60, y: 310, html: "params become the query string" },
      s: { k: "box", x: 60, y: 370, html: "<small>status</small>200" },
      j: { k: "box", x: 300, y: 370, w: 440, html: "<small>r.json()</small>{'results': [...]}" },
      e: {
        k: "text",
        x: 60,
        y: 520,
        w: 700,
        html: "A 4xx or 5xx status makes <code>raise_for_status</code> raise, instead of carrying on with bad data",
      },
    },
    steps: [
      {
        c: "<code>requests.get</code> sends the request, with a timeout",
        s: { code: { o: 1, hi: 0 }, u: { o: 1 }, ul: { o: 1 } },
      },
      {
        ch: "Status",
        c: "Check the status before trusting the response",
        q: [
          "What does <code>raise_for_status()</code> do on a 200?",
          ["Nothing", "Raises", "Returns the JSON"],
          0,
          "It only raises for error statuses (400 and up).",
        ],
        s: { code: { hi: 2 }, s: { o: 1 }, e: { o: 1 } },
      },
      {
        ch: "JSON",
        c: "<code>r.json()</code> turns the body into Python data",
        s: { code: { hi: 3 }, j: { o: 1 } },
      },
    ],
  });

  S("16.1", {
    title: "doctest runs the examples in your docstring",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("def") + " square(x):",
          '    """',
          "    &gt;&gt;&gt; square(3)",
          "    9",
          '    """',
          "    " + K("return") + " x * x",
        ],
        size: 25,
        w: 400,
      },
      run: { k: "box", x: 460, y: 80, html: "runs square(3)" },
      cmp: { k: "box", x: 460, y: 170, html: "expects 9" },
      ok: { k: "text", x: 460, y: 260, html: '<b class="an-ok">passed</b>' },
      bad: {
        k: "text",
        x: 60,
        y: 460,
        w: 700,
        html: 'Change the body to <code>x + x</code>: square(3) gives 6, and doctest reports <b class="an-no">Expected 9, Got 6</b>',
      },
    },
    steps: [
      { c: "The docstring shows an example, the way the prompt would", s: { code: { o: 1, hi: 2 } } },
      { ch: "Running", c: "doctest runs each <code>&gt;&gt;&gt;</code> line…", s: { run: { o: 1 } } },
      {
        c: "…and compares the output with the next line, exactly",
        s: { code: { hi: 3 }, cmp: { o: 1 }, ok: { o: 1 } },
      },
      {
        ch: "Failing",
        c: "A wrong answer is reported with both values",
        q: [
          "With <code>return x + x</code>, what does doctest say?",
          ["Expected 9, Got 6", "Nothing", "SyntaxError"],
          0,
          "3 + 3 is 6, which doesn't match the 9 written in the docstring.",
        ],
        s: { bad: { o: 1 } },
      },
    ],
  });

  S("16.2", {
    title: "unittest: a fresh start for every test",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          K("class") + " TestCart(unittest.TestCase):",
          "    " + K("def") + " setUp(self): self.cart = Cart()",
          "    " + K("def") + " test_add(self): ...",
          "    " + K("def") + " test_empty(self): ...",
        ],
        size: 24,
      },
      t1: { k: "box", x: 60, y: 300, html: "setUp → test_add" },
      t2: { k: "box", x: 400, y: 300, html: "setUp → test_empty" },
      n: {
        k: "text",
        x: 60,
        y: 420,
        w: 700,
        html: "Each test gets its own new cart: one test can't spoil another",
      },
      f: { k: "err", x: 40, y: 530, html: "AssertionError: 2 != 3" },
    },
    steps: [
      {
        c: "A TestCase groups tests; each <code>test_</code> method checks one behaviour",
        s: { code: { o: 1, hi: 2 } },
      },
      {
        ch: "setUp",
        c: "<code>setUp</code> runs before <b>every</b> test",
        q: [
          "How many times does setUp run for two tests?",
          ["Twice", "Once", "Never"],
          0,
          "It runs once before each test method.",
        ],
        s: { code: { hi: 1 }, t1: { o: 1 }, t2: { o: 1 }, n: { o: 1 } },
      },
      { ch: "Failures", c: "<code>assertEqual</code> reports both values when it fails", s: { f: { o: 1 } } },
    ],
  });

  S("16.3", {
    title: "Measure first: find the hot spot",
    actors: {
      b1: { k: "box", x: 40, y: 80, w: 120, html: "load" },
      b2: { k: "box", x: 170, y: 80, w: 480, html: "sort_names", cls: "lo" },
      b3: { k: "box", x: 660, y: 80, w: 100, html: "save" },
      l: { k: "lbl", x: 40, y: 40, html: "where the time goes (profiler)" },
      n: {
        k: "text",
        x: 60,
        y: 260,
        w: 700,
        html: "Speed up only <b>sort_names</b>; making load twice as fast would barely help",
      },
      t: {
        k: "text",
        x: 60,
        y: 400,
        w: 700,
        html: C("timeit") + " repeats a small snippet many times to compare two versions fairly",
      },
      m: { k: "card", x: 40, y: 540, html: "Measure, change, measure again." },
    },
    steps: [
      {
        c: "A profiler shows how long each function takes",
        s: { l: { o: 1 }, b1: { o: 1 }, b2: { o: 1 }, b3: { o: 1 } },
      },
      {
        ch: "Hot spot",
        c: "Most of the time is in one place",
        q: [
          "Which change helps most?",
          ["Speeding up sort_names", "Speeding up load", "Speeding up save"],
          0,
          "Optimising code that takes little time can't save much.",
        ],
        s: { n: { o: 1 } },
      },
      {
        ch: "timeit",
        c: "Then compare versions of that one piece with timeit",
        s: { t: { o: 1 }, m: { o: 1 } },
      },
    ],
  });

  S("17.1", {
    title: "Where the time really goes",
    actors: {
      a: {
        k: "box",
        x: 60,
        y: 80,
        w: 680,
        html: "<small>slow: a Python loop compares every pair</small>n × n steps",
      },
      b: {
        k: "box",
        x: 60,
        y: 220,
        w: 300,
        html: "<small>better algorithm: use a set</small>n steps",
        cls: "lo",
      },
      c: { k: "box", x: 60, y: 360, w: 300, html: "<small>built-ins and NumPy</small>loops run in C" },
      d: {
        k: "text",
        x: 60,
        y: 500,
        w: 700,
        html: "Extending Python in C is the last step, only for a measured hot spot",
      },
    },
    steps: [
      { c: "A slow program is usually slow because of the algorithm", s: { a: { o: 1 } } },
      {
        ch: "Algorithm",
        c: "A better data structure wins the most",
        q: [
          "What usually gives the biggest speed-up?",
          ["A better algorithm", "Rewriting in C", "A faster computer"],
          0,
          "Going from n × n steps to n steps beats any constant speed-up.",
        ],
        s: { b: { o: 1 } },
      },
      { ch: "Libraries", c: "Built-ins and libraries already run their loops in C", s: { c: { o: 1 } } },
      { c: "Only then consider writing an extension", s: { d: { o: 1 } } },
    ],
  });

  S("17.2", {
    title: "ctypes needs you to describe the C function",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "lib = ctypes.CDLL('libc.so.6')",
          "lib.strlen.argtypes = [ctypes.c_char_p]",
          "lib.strlen.restype = ctypes.c_size_t",
          "lib.strlen('café'.encode())",
        ],
        size: 23,
      },
      n: {
        k: "text",
        x: 60,
        y: 300,
        w: 700,
        html: "C keeps no type information, so Python must be told what goes in and what comes out",
      },
      r: { k: "val", x: 60, y: 430, html: "5", w: 120, h: 80 },
      rl: { k: "text", x: 210, y: 448, w: 560, html: "C counts bytes: é is two bytes in UTF-8" },
    },
    steps: [
      { c: "Load a compiled C library", s: { code: { o: 1, hi: 0 } } },
      {
        ch: "Types",
        c: "Declare the argument types and the result type",
        s: { code: { hi: 2 }, n: { o: 1 } },
      },
      {
        ch: "Bytes",
        c: "Text goes to C as bytes",
        q: [
          "What does <code>strlen</code> return for 'café' encoded as UTF-8?",
          ["5", "4", "6"],
          0,
          "C counts bytes, and é takes two of them.",
        ],
        s: { code: { hi: 3 }, r: { o: 1 }, rl: { o: 1 } },
      },
    ],
  });

  S("18.1", {
    title: "A project's layout",
    actors: {
      t: {
        k: "text",
        x: 60,
        y: 40,
        w: 700,
        html:
          C("myproj/") +
          "<br>&nbsp;&nbsp;" +
          C("pyproject.toml") +
          "<br>&nbsp;&nbsp;" +
          C("src/mytool/__init__.py") +
          "<br>&nbsp;&nbsp;" +
          C("tests/test_mytool.py"),
        size: 28,
      },
      p: {
        k: "box",
        x: 60,
        y: 300,
        w: 680,
        html: "<small>pyproject.toml</small>name, version, dependencies, [project.scripts]",
      },
      v: {
        k: "text",
        x: 60,
        y: 440,
        w: 700,
        html: "One virtual environment per project, then " + C("pip install -e ."),
      },
      s: {
        k: "text",
        x: 60,
        y: 560,
        w: 700,
        html: C('[project.scripts] mytool = "mytool:main"') + " gives you a <code>mytool</code> command",
      },
    },
    steps: [
      { c: "The src layout: the package in src/, tests beside it", s: { t: { o: 1 } } },
      { ch: "pyproject", c: "<code>pyproject.toml</code> describes the project", s: { p: { o: 1 } } },
      {
        ch: "Install",
        c: "An editable install means your changes take effect without reinstalling",
        q: [
          "What does <code>pip install -e .</code> give you?",
          ["An install that follows your source edits", "A copy frozen at install time", "A zip file"],
          0,
          "-e installs in editable mode, linking to your source folder.",
        ],
        s: { v: { o: 1 } },
      },
      { ch: "Commands", c: "A script entry turns a function into a command", s: { s: { o: 1 } } },
    ],
  });

  S("18.2", {
    title: "From source to a shareable wheel",
    actors: {
      a: { k: "box", x: 40, y: 80, html: "<small>your project</small>src + pyproject" },
      ar: { k: "arrow", x: 330, y: 120, x2: 390, y2: 120 },
      b: {
        k: "box",
        x: 400,
        y: 60,
        w: 360,
        html: "<small>dist/</small>mytool-1.0.tar.gz<br>mytool-1.0-py3-none-any.whl",
      },
      l: { k: "lbl", x: 40, y: 190, html: "python -m build" },
      w: {
        k: "text",
        x: 60,
        y: 300,
        w: 700,
        html: "A wheel is a zip; its name says the version and what it runs on",
      },
      u: {
        k: "text",
        x: 60,
        y: 420,
        w: 700,
        html: "twine uploads it: TestPyPI first, then PyPI. Every release needs a new version number.",
      },
    },
    steps: [
      { c: "Start from a project with a pyproject.toml", s: { a: { o: 1 } } },
      {
        ch: "Build",
        c: "<code>python -m build</code> makes a source archive and a wheel",
        s: { ar: { o: 1 }, b: { o: 1 }, l: { o: 1 } },
      },
      { c: "The wheel's name encodes version and compatibility", s: { w: { o: 1 } } },
      {
        ch: "Share",
        c: "Upload with twine",
        q: [
          "Can you upload version 1.0 again after fixing a typo?",
          ["No, it needs a new version", "Yes", "Only to TestPyPI"],
          0,
          "PyPI never lets a version be replaced: bump it to 1.0.1.",
        ],
        s: { u: { o: 1 } },
      },
    ],
  });

  S("19.1", {
    title: "Rough version first, then small safe steps",
    actors: {
      s1: { k: "box", x: 60, y: 60, w: 680, html: "<small>1</small>a rough script that works" },
      s2: { k: "box", x: 60, y: 160, w: 680, html: "<small>2</small>clearer names and functions" },
      s3: { k: "box", x: 60, y: 260, w: 680, html: "<small>3</small>error handling and tests" },
      s4: { k: "box", x: 60, y: 360, w: 680, html: "<small>4</small>settings, logging" },
      n: { k: "card", x: 40, y: 500, html: "After every step, the program still works." },
    },
    steps: [
      {
        c: "Build something rough that runs: it teaches you what the problem really is",
        s: { s1: { o: 1 } },
      },
      { ch: "Improve", c: "Then improve it one small step at a time", s: { s2: { o: 1 } } },
      { c: "…tests make the next steps safe…", s: { s3: { o: 1 } } },
      {
        c: "…and stop when it is good enough",
        q: [
          "What should be true after each improvement step?",
          ["The program still works", "Everything is rewritten", "There are no more changes to make"],
          0,
          "Small steps that keep the program working make mistakes easy to find.",
        ],
        s: { s4: { o: 1 }, n: { o: 1 } },
      },
    ],
  });

  S("19.2", {
    title: "Defaults first, then the config file wins",
    actors: {
      d: { k: "box", x: 60, y: 80, w: 320, html: "<small>defaults in code</small>port = 8000<br>debug = no" },
      f: {
        k: "box",
        x: 420,
        y: 80,
        w: 320,
        html: "<small>settings.ini</small>[server]<br>port = 9000",
        cls: "lo",
      },
      r: { k: "box", x: 200, y: 330, w: 400, html: "<small>result</small>port = 9000<br>debug = no" },
      g: {
        k: "text",
        x: 60,
        y: 510,
        w: 700,
        html: C("getint('server', 'port')") + " converts the text to a number",
      },
    },
    steps: [
      { c: "The code carries sensible defaults", s: { d: { o: 1 } } },
      { ch: "The file", c: "The config file sets only what differs", s: { f: { o: 1 } } },
      {
        ch: "Merge",
        c: "Load defaults first and the file second: the file wins, missing keys keep their defaults",
        q: [
          "What is <code>debug</code> after loading?",
          ["no, the default", "yes", "missing"],
          0,
          "The file doesn't mention debug, so the default stays.",
        ],
        s: { r: { o: 1 } },
      },
      { c: "Values in INI files are text until you convert them", s: { g: { o: 1 } } },
    ],
  });

  S("19.3", {
    title: "Logging levels decide what is shown",
    actors: {
      code: {
        k: "code",
        x: 40,
        y: 30,
        lines: [
          "logging.basicConfig(level=logging.INFO)",
          "log.debug('details')",
          "log.info('started')",
          "log.error('disk full')",
        ],
        size: 24,
      },
      th: { k: "lbl", x: 60, y: 280, html: "threshold: INFO" },
      l1: { k: "box", x: 60, y: 320, html: "DEBUG", cls: "dim" },
      l2: { k: "box", x: 260, y: 320, html: "INFO" },
      l3: { k: "box", x: 460, y: 320, html: "ERROR", cls: "lo" },
      out: { k: "out", x: 60, y: 470, html: "" },
    },
    steps: [
      {
        c: "Configure once: messages below INFO are ignored",
        s: { code: { o: 1, hi: 0 }, th: { o: 1 }, l1: { o: 1 }, l2: { o: 1 }, l3: { o: 1 } },
      },
      {
        ch: "Below",
        c: "<code>debug</code> is below the threshold, so nothing is shown",
        q: [
          "Does <code>log.debug('details')</code> appear?",
          ["No", "Yes", "Only in a file"],
          0,
          "DEBUG is lower than the INFO threshold. Lower the threshold to see it, without editing the code.",
        ],
        s: { code: { hi: 1 }, out: { o: 1 } },
      },
      {
        ch: "At or above",
        c: "INFO and ERROR pass, each with its level",
        s: { code: { hi: 3 }, out: { html: "INFO:root:started<br>ERROR:root:disk full" } },
      },
    ],
  });
})();
