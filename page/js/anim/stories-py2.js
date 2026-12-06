/* Python course: animations for the projects, Track 2 and the specialisations (flow and codeflow shorthands). */
(function () {
  var K = function (s) {
    return '<span class="k">' + s + "</span>";
  };
  var Cm = function (s) {
    return '<span class="c">' + s + "</span>";
  };
  var C = function (s) {
    return "<code>" + s + "</code>";
  };
  var F = ANIM.flow,
    CF = ANIM.codeflow;
  var Q = function (q, opts, why) {
    return [q, opts, 0, why];
  };

  /* ---------------- projects */
  F("P1.1", "Plain text in, HTML out: the plan", [
    {
      ch: "Input",
      c: "Decide the conventions first: blank lines separate blocks",
      t: "input",
      b: "a text file: a title line, then paragraphs separated by blank lines",
    },
    {
      ch: "Blocks",
      c: "A generator hands out one block at a time",
      t: "blocks()",
      b: "yields each paragraph as it reads, without loading everything into a list",
    },
    {
      ch: "Markup",
      c: "Escape the text, then add tags",
      t: "html.escape, then tags",
      b: "<code>&lt;</code> in the text becomes <code>&amp;lt;</code> before any <code>&lt;p&gt;</code> is added",
      q: Q(
        "Why escape before adding tags?",
        ["So text like < isn't read as HTML", "To make it faster", "Browsers require it"],
        "Escaping first keeps the reader's text from being mistaken for markup.",
      ),
    },
    {
      c: "The result is a page any browser can show",
      t: "output",
      b: "<code>&lt;h1&gt;</code> for the title, <code>&lt;p&gt;</code> for each block",
      lo: true,
    },
  ]);
  CF(
    "P1.2",
    "The simplest version that works",
    [
      K("import") + " sys, re",
      "text = sys.stdin.read()",
      K("for") + " block " + K("in") + " text.split('\\n\\n'):",
      "    print('&lt;p&gt;' + block + '&lt;/p&gt;')",
    ],
    [
      {
        ch: "Read",
        c: "Read everything from standard input",
        hi: 1,
        t: "redirection",
        b: C("python markup.py &lt; test.txt &gt; test.html"),
      },
      {
        ch: "Blocks",
        c: "Split into blocks and wrap each one",
        hi: 3,
        out: "&lt;p&gt;First paragraph&lt;/p&gt;",
      },
      {
        c: "Look at the output before improving anything",
        t: "next",
        b: "headings, emphasis and lists come in the second version",
        q: Q(
          "Why build the crude version first?",
          ["To see the whole pipeline working end to end", "It is the final design", "Tests require it"],
          "A working end-to-end version shows what really needs improving.",
        ),
      },
    ],
  );
  F("P1.3", "Rules decide, handlers write", [
    {
      ch: "Rules",
      c: "Each rule decides whether a block is a heading, a list item, a paragraph…",
      t: "rules",
      b: "HeadingRule, ListItemRule, ParagraphRule: each has <code>condition(block)</code>",
    },
    {
      ch: "Handlers",
      c: "A handler knows how to write each kind",
      t: "handler",
      b: "<code>start('heading')</code>, <code>end('heading')</code>: only the output format lives here",
    },
    {
      ch: "Dispatch",
      c: "<code>getattr</code> finds the method by name",
      t: "getattr(self, 'start_' + name)",
      b: "a new block kind only needs a new rule and two methods",
      q: Q(
        "What does separating rules from handlers buy you?",
        ["Another output format only needs a new handler", "Fewer files", "Faster parsing"],
        "Deciding and writing change for different reasons, so they live apart.",
      ),
    },
    {
      c: "Order matters: the first rule that matches wins",
      t: "order",
      b: "specific rules before the general paragraph rule",
      lo: true,
    },
  ]);
  F("P2.1", "Plan the chart", [
    {
      ch: "Question",
      c: "Start from the question the chart answers",
      t: "question",
      b: "How did the temperature change over the month?",
    },
    {
      ch: "Kind",
      c: "Match the chart to the data",
      t: "chart kind",
      b: "line for time · bar for categories · scatter for relationships",
      q: Q(
        "Which chart shows a trend over days?",
        ["Line", "Bar", "Pie"],
        "Time on the x-axis is what line charts are for.",
      ),
    },
    {
      c: "Install the library in the project's environment",
      t: "setup",
      b: C("python -m pip install matplotlib"),
      lo: true,
    },
  ]);
  CF(
    "P2.2",
    "fig, ax and the set_ methods",
    [
      K("import") + " matplotlib.pyplot " + K("as") + " plt",
      "fig, ax = plt.subplots()",
      "ax.plot(days, temps, label='Montréal')",
      "ax.set_title('Daily high, March')",
      "ax.set_xlabel('day'); ax.set_ylabel('°C')",
      "ax.legend(); fig.savefig('march.png')",
    ],
    [
      { ch: "Figure", c: "<code>subplots()</code> gives the figure and one set of axes", hi: 1 },
      {
        ch: "Plot",
        c: "Draw the data on the axes",
        hi: 2,
        t: "data",
        b: "one line per series; label it for the legend",
      },
      {
        ch: "Label",
        c: "Every chart needs a title and labelled axes with units",
        hi: 4,
        t: "labels",
        b: "title, x label, y label (with units)",
        q: Q(
          "What does a reader need besides the line?",
          ["Title, axis labels with units, a legend", "Nothing", "Grid lines only"],
          "Without labels a chart can't be read.",
        ),
      },
      { ch: "Save", c: "Save it to a file", hi: 5, out: "march.png" },
    ],
  );
  F("P2.3", "Live data, with a fallback", [
    {
      ch: "Fetch",
      c: "Download fresh data so the chart stays current",
      t: "fetch",
      b: "urlopen(url, timeout=10)",
    },
    {
      ch: "Cache",
      c: "Save each good download",
      t: "cache",
      b: "write it to <code>data.json</code> after it parses correctly",
    },
    {
      ch: "Fallback",
      c: "If the network fails, use the cache",
      t: "fallback",
      b: "except URLError: load the cached file and note its date",
      q: Q(
        "What happens offline?",
        ["The cached data is charted", "The program crashes", "An empty chart"],
        "The fallback keeps the program useful when the network isn't.",
      ),
    },
    {
      c: "Annotate the one point that matters",
      t: "annotate",
      b: "ax.annotate('record high', xy=(day, temp))",
      lo: true,
    },
  ]);
  F("P3.1", "Plan the site generator", [
    {
      ch: "Structure",
      c: "Design the XML first: the code will mirror it",
      t: "website.xml",
      b: '&lt;directory name="blog"&gt; &lt;page name="index"&gt;…',
    },
    {
      ch: "Two parsers",
      c: "ElementTree loads the whole tree; SAX streams events",
      t: "choice",
      b: "ElementTree: walk and search · SAX: little memory for big files",
    },
    {
      c: "Each directory becomes a folder, each page a file",
      t: "output",
      b: "blog/index.html",
      lo: true,
      q: Q(
        "Which parser uses less memory on a huge file?",
        ["SAX", "ElementTree", "Both the same"],
        "SAX handles events as it reads instead of building the whole tree.",
      ),
    },
  ]);
  CF(
    "P3.2",
    "Walk the tree recursively",
    [
      K("def") + " build(node, path):",
      "    " + K("for") + " child " + K("in") + " node:",
      "        " + K("if") + " child.tag == 'directory':",
      "            build(child, path / child.get('name'))",
      "        " + K("else") + ":",
      "            page = path / (child.get('name') + '.html')",
      "            page.write_text(…)",
    ],
    [
      {
        ch: "Recursion",
        c: "A directory calls build again for its children",
        hi: 3,
        t: "recursion",
        b: "the tree's shape decides the folder structure",
      },
      {
        ch: "Pages",
        c: "A page is written as a file",
        hi: 6,
        t: "pathlib",
        b: C("mkdir(parents=True)") + " makes nested folders",
      },
      {
        c: "Generate into a throwaway folder you can delete and rebuild",
        t: "output",
        b: "public/ is always regenerated from website.xml",
        q: Q(
          "What decides how deep the folders go?",
          ["The nesting in the XML", "A setting", "The page names"],
          "build follows the XML tree, one level per directory element.",
        ),
      },
    ],
  );
  F("P3.3", "SAX: events and a stack", [
    {
      ch: "Events",
      c: "SAX calls you for start tags, text and end tags",
      t: "handler",
      b: "startElement('page', attrs) · characters('…') · endElement('page')",
    },
    {
      ch: "Dispatch",
      c: "Route each event to a method named after the tag",
      t: "getattr",
      b: "startElement → start_page, start_directory …",
    },
    {
      ch: "Stack",
      c: "A stack remembers which directory you are in",
      t: "stack",
      b: "push on &lt;directory&gt;, pop on &lt;/directory&gt;",
      q: Q(
        "What is on top of the stack while reading a page?",
        ["The directory that contains it", "The root", "The page"],
        "Each directory is pushed when it starts and popped when it ends.",
      ),
    },
  ]);
  F("P4.1", "RSS in, news out", [
    {
      ch: "RSS",
      c: "RSS is XML: a channel with items",
      t: "feed",
      b: "&lt;item&gt; &lt;title&gt; &lt;link&gt; &lt;pubDate&gt;",
    },
    {
      ch: "Design",
      c: "Sources produce items; destinations show them",
      t: "design",
      b: "source → NewsItem(title, link, date) → destination",
    },
    {
      c: "Parse dates into datetime objects so items can be sorted",
      t: "dates",
      b: "email.utils.parsedate_to_datetime",
      lo: true,
      q: Q(
        "Why convert dates instead of sorting the text?",
        ["Text dates don't sort in time order", "datetime is shorter", "RSS requires it"],
        "'Mon, 2 Mar' sorts alphabetically, not chronologically.",
      ),
    },
  ]);
  F("P4.2", "One source, one destination, end to end", [
    { ch: "Fetch", c: "Small functions: fetch…", t: "fetch(url)", b: "bytes from the web" },
    { ch: "Parse", c: "…parse…", t: "parse(data)", b: "a list of NewsItem" },
    { ch: "Show", c: "…show", t: "show(items)", b: "print titles and links" },
    {
      ch: "Errors",
      c: "A broken feed shouldn't stop the others",
      t: "per feed",
      b: "catch URLError, HTTPError, ParseError, report it, move on",
      lo: true,
      q: Q(
        "Feed 2 of 3 is down. What happens?",
        ["Feeds 1 and 3 are still shown", "Nothing is shown", "It retries forever"],
        "Errors are caught per feed.",
      ),
    },
  ]);
  F("P4.3", "Plug-in sources and destinations", [
    {
      ch: "Agent",
      c: "An agent connects any sources to any destinations",
      t: "NewsAgent",
      b: "collects items from every source, hands them to every destination",
    },
    {
      ch: "Duck typing",
      c: "Anything with the right method plugs in",
      t: "interface",
      b: "a source has <code>get_items()</code>, a destination has <code>receive_items(items)</code>",
      q: Q(
        "Does a new source need to inherit from a base class?",
        ["No, it only needs get_items()", "Yes", "Only for RSS"],
        "Duck typing: what it can do matters, not its type.",
      ),
    },
    {
      c: "New features become new classes, not edits",
      t: "ideas",
      b: "a filter, an HTML page destination, a deduplicator",
      lo: true,
    },
  ]);
  F("P5.1", "Plan the chat server", [
    {
      ch: "Job",
      c: "Accept many clients, name them, pass lines between them",
      t: "chat",
      b: "connect → choose a name → every line goes to everyone else",
    },
    { ch: "Clients", c: "No client to write: nc or telnet will do", t: "test", b: C("nc localhost 5005") },
    {
      c: "asyncio lets one thread wait on many connections",
      t: "approach",
      b: "asyncio.start_server(handle, host, port)",
      lo: true,
      q: Q(
        "Why asyncio for a chat server?",
        ["Clients spend most time waiting", "It is faster at maths", "Sockets require it"],
        "Waiting connections are exactly what asyncio juggles well.",
      ),
    },
  ]);
  CF(
    "P5.2",
    "Broadcast to everyone else",
    [
      "writers = set()",
      K("async def") + " handle(reader, writer):",
      "    writers.add(writer)",
      "    " + K("while True") + ":",
      "        line = " + K("await") + " reader.readline()",
      "        " + K("if not") + " line: " + K("break"),
      "        " + K("for") + " w " + K("in") + " writers - {writer}: w.write(line)",
      "    writers.discard(writer)",
    ],
    [
      { ch: "Remember", c: "The server remembers every writer", hi: 2 },
      {
        ch: "Broadcast",
        c: "Each line goes to everyone except the sender",
        hi: 6,
        t: "set difference",
        b: "writers - {writer}",
      },
      {
        ch: "Leaving",
        c: "<code>readline()</code> returning b'' means the client left",
        hi: 5,
        q: Q(
          "What does readline() return when a client disconnects?",
          ["b''", "None", "It raises"],
          "An empty bytes object marks the end of the stream.",
        ),
      },
    ],
  );
  F("P5.3", "Commands and rooms", [
    {
      ch: "Commands",
      c: "Lines starting with / are commands",
      t: "/nick ada",
      b: "line.partition(' ') splits the command from its argument",
    },
    {
      ch: "Dispatch",
      c: "Find the method by name",
      t: "getattr(self, 'do_' + cmd)",
      b: "an unknown command gets a friendly error",
    },
    {
      ch: "State",
      c: "A User object holds each client's name and room",
      t: "User",
      b: "name, room, writer",
      lo: true,
      q: Q(
        "What does '/nick ada'.partition(' ') give?",
        ["('/nick', ' ', 'ada')", "['/nick', 'ada']", "'ada'"],
        "partition always returns three parts: before, separator, after.",
      ),
    },
  ]);
  F("P6.1", "Plan the editor", [
    {
      ch: "Forms",
      c: "Forms send values: GET to read, POST to change",
      t: "HTTP",
      b: "GET /edit?file=notes.txt · POST /save",
    },
    {
      ch: "Flask",
      c: "Flask maps addresses to functions",
      t: "routes",
      b: "request.args for GET, request.form for POST",
    },
    {
      c: "Never trust a file name from the browser",
      t: "safety",
      b: "resolve the path and check it stays inside the data folder",
      lo: true,
      q: Q(
        "Someone asks for file=../../etc/passwd. What should happen?",
        ["Refuse: it leaves the data folder", "Open it", "Ask the user"],
        "Resolving and checking the path blocks directory traversal.",
      ),
    },
  ]);
  F("P6.2", "Choose, edit, save", [
    { ch: "Choose", c: "Page 1 lists the files", t: "/", b: "a link per file" },
    {
      ch: "Edit",
      c: "Page 2 shows the text in a form",
      t: "/edit",
      b: "a textarea, plus a hidden field with the file name",
    },
    {
      ch: "Save",
      c: "Page 3 writes it back",
      t: "/save (POST)",
      b: "check the path, write, redirect back",
      lo: true,
      q: Q(
        "How does /save know which file to write?",
        ["The hidden field in the form", "A cookie", "It guesses"],
        "The hidden input travels with the form data.",
      ),
    },
  ]);
  F("P6.3", "Logins: hashes and sessions", [
    {
      ch: "Hashes",
      c: "Store a password hash, never the password",
      t: "register",
      b: "generate_password_hash('s3cret') → 'scrypt:…'",
    },
    { ch: "Check", c: "Verify by hashing again", t: "login", b: "check_password_hash(stored, typed)" },
    {
      ch: "Session",
      c: "A signed session remembers who logged in",
      t: "session",
      b: "needs app.secret_key; the browser can read it but not change it",
    },
    {
      c: "A decorator guards the pages that need a login",
      t: "@login_required",
      b: "redirects to /login when there is no user in the session",
      lo: true,
      q: Q(
        "Why can't a user edit their session cookie to become admin?",
        ["It is signed with the secret key", "It is encrypted with their password", "Browsers block it"],
        "Changing it breaks the signature, so Flask rejects it.",
      ),
    },
  ]);
  F("P7.1", "Threads from one table", [
    {
      ch: "reply_to",
      c: "Each message may point at the one it answers",
      t: "messages",
      b: "id · subject · text · reply_to",
    },
    {
      ch: "Starters",
      c: "Thread starters have no parent",
      t: "query",
      b: "WHERE reply_to IS NULL",
      q: Q(
        "Why IS NULL and not = NULL?",
        ["NULL is never equal to anything in SQL", "Both work", "IS is faster"],
        "In SQL, NULL = NULL isn't true, so you must test with IS NULL.",
      ),
    },
    {
      c: "Group the rest under their parents to draw the tree",
      t: "tree",
      b: "children[reply_to].append(message)",
      lo: true,
    },
  ]);
  F("P7.2", "Render the tree recursively", [
    { ch: "Load", c: "Load all messages once", t: "one query", b: "then group them by reply_to in Python" },
    {
      ch: "Template",
      c: "A recursive template loop draws each level",
      t: "Jinja",
      b: "{% for m in children[none] recursive %} … {{ loop(children[m.id]) }}",
    },
    {
      ch: "Reply",
      c: "A hidden reply_to field links a reply to its parent",
      t: "form",
      b: "insert with ? placeholders",
      lo: true,
      q: Q(
        "How deep can replies go?",
        ["Any depth: the loop recurses", "Two levels", "Ten levels"],
        "The recursive loop calls itself for each level of children.",
      ),
    },
  ]);
  F("P7.3", "Safe, validated, paged", [
    {
      ch: "Escape",
      c: "All user text is escaped; templates do it for you",
      t: "XSS",
      b: "&lt;script&gt; is shown, not run",
    },
    {
      ch: "Validate",
      c: "Bad input shows the form again with messages",
      t: "validation",
      b: "subject required, text under 2,000 characters",
    },
    {
      ch: "Pages",
      c: "LIMIT and OFFSET return one page of threads",
      t: "paging",
      b: "LIMIT 20 OFFSET 40 → page 3",
      lo: true,
      q: Q(
        "Which rows does LIMIT 20 OFFSET 40 return?",
        ["Rows 41 to 60", "Rows 40 to 60", "Rows 1 to 20"],
        "OFFSET skips 40 rows, LIMIT takes the next 20.",
      ),
    },
  ]);
  F("P8.1", "Plan the peer", [
    {
      ch: "P2P",
      c: "Every node serves and asks: no central server",
      t: "peers",
      b: "each peer knows a few others",
    },
    {
      ch: "XML-RPC",
      c: "Remote calls look like local function calls",
      t: "xmlrpc",
      b: "proxy.query('song.mp3')",
    },
    {
      c: "Each peer offers files from one shared folder",
      t: "shared folder",
      b: "query asks: do you have it, or does someone you know?",
      lo: true,
      q: Q(
        "Who answers a query when the file isn't local?",
        ["The peer asks its known peers", "A central server", "Nobody"],
        "Queries spread from peer to peer.",
      ),
    },
  ]);
  F("P8.2", "A Node served over XML-RPC", [
    {
      ch: "Serve",
      c: "<code>register_instance</code> exposes a Node's methods",
      t: "server",
      b: "SimpleXMLRPCServer(...).register_instance(node)",
    },
    {
      ch: "Query",
      c: "Check your own folder, then ask peers you haven't asked",
      t: "query(name, history)",
      b: "history stops queries going round in circles",
    },
    {
      ch: "Fetch",
      c: "Copy the file bytes when someone has it",
      t: "fetch",
      b: "Binary data travels as xmlrpc.client.Binary",
      lo: true,
      q: Q(
        "Why pass a history of visited peers?",
        ["To avoid asking the same peer twice in a loop", "For logging", "XML-RPC needs it"],
        "Without it, peers that know each other could forward forever.",
      ),
    },
  ]);
  F("P8.3", "Safe paths and a little shell", [
    {
      ch: "Safety",
      c: "Every requested name must stay inside the shared folder",
      t: "check",
      b: "path.resolve() must start with the folder's resolved path",
    },
    { ch: "Codes", c: "Named result codes explain failures", t: "results", b: "OK · FAIL · ACCESS_DENIED" },
    {
      ch: "Shell",
      c: "cmd.Cmd builds an interactive prompt",
      t: "cmd.Cmd",
      b: "do_fetch, do_exit become commands",
      lo: true,
      q: Q(
        "What does a method named do_fetch become in cmd.Cmd?",
        ["The command 'fetch'", "A private helper", "Nothing"],
        "cmd.Cmd turns do_* methods into commands.",
      ),
    },
  ]);
  F("P9.1", "Plan the GUI", [
    {
      ch: "Sketch",
      c: "Sketch the window before writing it",
      t: "layout",
      b: "a URL box, a file box, a Fetch button, a list of files",
    },
    {
      ch: "Separate",
      c: "Keep the interface apart from the logic",
      t: "design",
      b: "the window calls the peer; the peer knows nothing about windows",
      q: Q(
        "Why keep the peer free of tkinter code?",
        ["It stays testable and reusable", "tkinter is slow", "It's required"],
        "The same peer can run with a GUI, a shell or tests.",
      ),
    },
    {
      c: "tkinter: create, place, connect, run",
      t: "steps",
      b: "widgets · grid · command= · mainloop()",
      lo: true,
    },
  ]);
  F("P9.2", "The peer behind the window", [
    {
      ch: "Thread",
      c: "Start the peer server in a background thread",
      t: "start",
      b: "threading.Thread(target=server.serve_forever, daemon=True)",
    },
    {
      ch: "Button",
      c: "The button asks the peer, then refreshes the list",
      t: "handler",
      b: "fetch(name) → update the listbox from the folder",
    },
    {
      ch: "Errors",
      c: "Show problems in the window",
      t: "messagebox",
      b: "showerror('Fetch', 'Couldn't find it')",
      lo: true,
      q: Q(
        "Why run the server in a thread?",
        ["mainloop() must keep the window responsive", "Servers need two threads", "To use more cores"],
        "Both serve_forever and mainloop block, so one needs its own thread.",
      ),
    },
  ]);
  F("P9.3", "Keep the window responsive", [
    {
      ch: "Freeze",
      c: "Slow work in a button handler freezes the window",
      t: "problem",
      b: "the window can't redraw while the handler runs",
    },
    {
      ch: "Thread",
      c: "Do the slow work in a thread",
      t: "fix",
      b: "the thread puts its result on a queue.Queue",
    },
    {
      ch: "Main thread",
      c: "Only the main thread touches widgets",
      t: "after()",
      b: "root.after(100, check_queue) reads results and updates the list",
      lo: true,
      q: Q(
        "May the worker thread update the listbox directly?",
        ["No, only the main thread", "Yes", "Only with a lock"],
        "tkinter isn't thread-safe: hand results back through the queue.",
      ),
    },
  ]);
  F("P10.1", "The game loop", [
    { ch: "Events", c: "Every frame: handle events…", t: "1", b: "quit, key presses" },
    { ch: "Update", c: "…update the world…", t: "2", b: "move the player and the falling objects" },
    { ch: "Draw", c: "…draw it…", t: "3", b: "clear, blit sprites, display.flip()" },
    {
      ch: "Tick",
      c: "…then wait to keep a steady speed",
      t: "4",
      b: "clock.tick(60): at most 60 frames a second",
      lo: true,
      q: Q(
        "What does clock.tick(60) do?",
        ["Limits the loop to 60 frames a second", "Waits 60 seconds", "Counts to 60"],
        "It sleeps just enough to keep the frame rate steady.",
      ),
    },
  ]);
  F("P10.2", "Rects move, collide and count", [
    {
      ch: "Rect",
      c: "<code>pygame.Rect</code> holds position and size",
      t: "player",
      b: "player.move_ip(dx, 0), player.clamp_ip(screen)",
    },
    {
      ch: "Spawn",
      c: "Spawn, move and remove objects each frame",
      t: "objects",
      b: "remove the ones below the screen and add 1 to dodged",
    },
    {
      ch: "Collide",
      c: "One method checks hits",
      t: "collision",
      b: "player.colliderect(rock) → game over",
      lo: true,
      q: Q(
        "When does dodged go up?",
        ["When a rock leaves the bottom of the screen", "Every frame", "On a collision"],
        "Removed rocks that never hit you count as dodged.",
      ),
    },
  ]);
  F("P10.3", "Screens as states", [
    {
      ch: "State",
      c: "One variable says which screen is showing",
      t: "state",
      b: "'menu' · 'playing' · 'game_over'",
    },
    {
      ch: "Transitions",
      c: "A table says which events move between them",
      t: "transitions",
      b: "menu + Space → playing · playing + hit → game_over",
    },
    {
      ch: "Draw",
      c: "Only 'playing' updates the game; each state draws its own screen",
      t: "loop",
      b: "draw[state]()",
      lo: true,
      q: Q(
        "What happens to the rocks while on the menu?",
        ["They don't move", "They keep falling", "They reset every frame"],
        "Only the playing state updates the world.",
      ),
    },
  ]);
  /* ---------------- Track 2: A1 to A4 */
  F("A1.1", "REPL, scripts and exit codes", [
    {
      ch: "REPL",
      c: "The REPL is for trying things",
      t: ">>>",
      b: "type an expression, see its value at once",
    },
    {
      ch: "Scripts",
      c: "A script keeps the program; arguments arrive in sys.argv",
      t: "python tool.py data.csv",
      b: "sys.argv == ['tool.py', 'data.csv']",
    },
    {
      ch: "Exit codes",
      c: "Report failure with a non-zero exit code",
      t: "sys.exit(1)",
      b: "0 means success; anything else tells scripts and CI that it failed",
      lo: true,
      q: Q(
        "What exit code means success?",
        ["0", "1", "-1"],
        "Shells and CI treat 0 as success and anything else as failure.",
      ),
    },
  ]);
  CF(
    "A1.2",
    "Exact and inexact numbers",
    [
      "7 // 2, -7 // 2",
      "0.1 + 0.2 == 0.3",
      K("from") + " decimal " + K("import") + " Decimal",
      "Decimal('0.1') + Decimal('0.2')",
    ],
    [
      {
        ch: "Floor division",
        c: "<code>//</code> rounds towards negative infinity",
        hi: 0,
        out: "(3, -4)",
        q: Q(
          "What is -7 // 2?",
          ["-4", "-3", "-3.5"],
          "Floor division always rounds down, and down from -3.5 is -4.",
        ),
      },
      {
        ch: "Floats",
        c: "Floats are close approximations",
        hi: 1,
        out: "False",
        t: "why",
        b: "0.1 has no exact binary form, so the sum is 0.30000000000000004",
      },
      { ch: "Decimal", c: "Decimal is exact for decimal amounts like money", hi: 3, out: "Decimal('0.3')" },
    ],
  );
  CF(
    "A1.3",
    "Truthiness, short circuits and match",
    [
      "name = '' " + K("or") + " 'guest'",
      "0 &lt; x &lt; 10",
      K("match") + " command.split():",
      "    " + K("case") + " ['go', direction]: move(direction)",
      "    " + K("case") + " ['quit']: stop()",
    ],
    [
      {
        ch: "or",
        c: "<code>or</code> returns the first true operand",
        hi: 0,
        t: "falsy",
        b: "'' · 0 · None · [] · {} are false; everything else is true",
        out: "'guest'",
      },
      {
        ch: "Chains",
        c: "Comparisons chain",
        hi: 1,
        t: "chain",
        b: "0 &lt; x &lt; 10 means 0 &lt; x and x &lt; 10",
      },
      {
        ch: "match",
        c: "<code>match</code> checks the <b>shape</b> of a value",
        hi: 3,
        t: "pattern",
        b: "'go north'.split() is ['go', 'north'], so direction = 'north'",
        q: Q(
          "Which case matches 'go north'?",
          ["['go', direction]", "['quit']", "Neither"],
          "A two-item list starting with 'go' fits the first pattern.",
        ),
      },
    ],
  );
  CF(
    "A1.4",
    "Loop over items, not indexes",
    [
      K("for") + " name " + K("in") + " names: …",
      K("for") + " i, name " + K("in") + " enumerate(names, start=1): …",
      K("for") + " n, s " + K("in") + " zip(names, scores, strict=" + K("True") + "): …",
    ],
    [
      { ch: "Items", c: "Loop over the items directly", hi: 0 },
      {
        ch: "enumerate",
        c: "Need positions too? enumerate",
        hi: 1,
        t: "enumerate",
        b: "(1, 'ada'), (2, 'bo') …",
      },
      {
        ch: "zip",
        c: "zip pairs sequences; strict catches a length mismatch",
        hi: 2,
        q: Q(
          "What does zip(..., strict=True) do with lists of different lengths?",
          ["Raises ValueError", "Stops at the shorter", "Pads with None"],
          "strict=True turns a silent truncation into an error.",
        ),
      },
    ],
  );
  CF(
    "A1.5",
    "Lists, tuples and shallow copies",
    ["a = [[1, 2], [3]]", "b = a.copy()", "b[0].append(9)", "a"],
    [
      {
        ch: "Copy",
        c: "<code>copy()</code> makes a new outer list…",
        hi: 1,
        t: "shallow",
        b: "a and b are different lists, but they hold the <b>same</b> inner lists",
      },
      {
        ch: "Shared inside",
        c: "…so changing an inner list shows through both",
        hi: 3,
        out: "[[1, 2, 9], [3]]",
        q: Q(
          "Does a change after b[0].append(9)?",
          ["Yes", "No", "Only a[1]"],
          "A shallow copy shares the inner objects. copy.deepcopy copies them too.",
        ),
      },
      {
        ch: "Tuples",
        c: "Tuples are fixed records and can be dictionary keys",
        t: "use",
        b: "points[(3, 4)] = 'treasure'",
      },
    ],
  );
  F("A1.6", "Dicts and sets are hash tables", [
    {
      ch: "Hashing",
      c: "A key is hashed to find its slot directly",
      t: "lookup",
      b: "hash('ada') → slot → value: as fast with a million keys as with ten",
    },
    {
      ch: "Hashable",
      c: "Keys must be hashable (immutable)",
      t: "keys",
      b: "str, int, tuple ✓ · list, dict ✗",
      q: Q(
        "Can a list be a dictionary key?",
        ["No", "Yes", "Only if sorted"],
        "Lists can change, so they have no stable hash.",
      ),
    },
    {
      ch: "Tools",
      c: "get, setdefault and | cover most needs",
      t: "methods",
      b: "d.get(k, 0) · d.setdefault(k, []) · d1 | d2",
      lo: true,
    },
  ]);
  CF(
    "A1.7",
    "Parameter kinds, and the mutable default trap",
    [
      K("def") + " f(a, /, b, *args, c, **kw): …",
      K("def") + " add(item, box=[]):",
      "    box.append(item); " + K("return") + " box",
      "add(1); add(2)",
    ],
    [
      {
        ch: "Kinds",
        c: "Positional-only, normal, extra, keyword-only, extra keywords",
        hi: 0,
        t: "the line",
        b: "a before / is positional-only; c after *args is keyword-only",
      },
      { ch: "The trap", c: "A default is created <b>once</b>, when def runs", hi: 1 },
      {
        c: "So every call shares the same list",
        hi: 3,
        out: "[1, 2]",
        q: Q(
          "What does the second call return?",
          ["[1, 2]", "[2]", "[]"],
          "The default list was made once and keeps what earlier calls appended.",
        ),
      },
      {
        ch: "Fix",
        c: "Use None and make a new list inside",
        t: "fix",
        b: "def add(item, box=None): box = [] if box is None else box",
      },
    ],
  );
  CF(
    "A1.8",
    "Handle errors where you can act",
    [
      K("try") + ":",
      "    cfg = load(path)",
      K("except") + " FileNotFoundError:",
      "    cfg = DEFAULTS",
      K("else") + ":",
      "    log.info('loaded')",
      K("finally") + ":",
      "    cleanup()",
    ],
    [
      { ch: "try", c: "Protect only the risky call", hi: 1 },
      {
        ch: "except",
        c: "Catch the specific error you can handle",
        hi: 3,
        t: "specific",
        b: "a missing file means defaults; other errors still surface",
      },
      {
        ch: "else / finally",
        c: "else runs on success, finally always",
        hi: 7,
        q: Q(
          "A PermissionError happens in load. What runs?",
          ["finally, then the error propagates", "except", "else"],
          "Only FileNotFoundError is caught; finally still runs.",
        ),
      },
    ],
  );
  F("A1.P", "Contact book: data first, loop last", [
    {
      ch: "Model",
      c: "Plan the data model",
      t: "data",
      b: "contacts: {normalised name: {phone, email}} saved as JSON",
    },
    {
      ch: "Functions",
      c: "Pure functions validate and raise",
      t: "logic",
      b: "add_contact, find, remove: no input() or print() inside",
    },
    {
      ch: "Loop",
      c: "The command loop only dispatches",
      t: "CLI",
      b: "read a command → call a function → print the result or the error",
      lo: true,
      q: Q(
        "Why keep input() out of add_contact?",
        ["So it can be tested without typing", "input() is slow", "JSON needs it"],
        "Pure functions are easy to test and reuse.",
      ),
    },
  ]);
  CF(
    "A2.1",
    "Comprehensions: filter at the end, transform at the front",
    [
      "[n * n " + K("for") + " n " + K("in") + " nums " + K("if") + " n % 2 == 0]",
      "['even' " + K("if") + " n % 2 == 0 " + K("else") + " 'odd' " + K("for") + " n " + K("in") + " nums]",
      "{w: len(w) " + K("for") + " w " + K("in") + " words}",
      "sum(n * n " + K("for") + " n " + K("in") + " nums)",
    ],
    [
      { ch: "Filter", c: "A trailing <code>if</code> filters", hi: 0 },
      {
        ch: "Transform",
        c: "A leading <code>x if c else y</code> transforms every item",
        hi: 1,
        q: Q(
          "Which keeps every item?",
          ["The leading if … else", "The trailing if", "Both drop items"],
          "A conditional expression changes each value; a trailing if removes some.",
        ),
      },
      { ch: "Dicts", c: "Dict and set comprehensions use braces", hi: 2 },
      {
        ch: "Lazy",
        c: "Without brackets it is a lazy generator",
        hi: 3,
        t: "generator expression",
        b: "no list is built: values flow straight into sum",
      },
    ],
  );
  CF(
    "A2.2",
    "Key functions decide what is compared",
    [
      "people.sort(key=" + K("lambda") + " p: p.age)",
      "sorted(words, key=str.lower)",
      "sorted(rows, key=" + K("lambda") + " r: (-r.score, r.name))",
    ],
    [
      {
        ch: "key",
        c: "<code>key</code> computes the value to compare",
        hi: 0,
        t: "in place",
        b: "list.sort changes the list and returns None",
      },
      { ch: "New list", c: "<code>sorted</code> returns a new list", hi: 1 },
      {
        ch: "Several fields",
        c: "A tuple key sorts by several fields",
        hi: 2,
        t: "tuple key",
        b: "highest score first (negated), then name A to Z",
        q: Q(
          "Two rows have score 90. Which comes first?",
          ["The one whose name is earlier alphabetically", "The one added first", "Random"],
          "Ties on the first part of the tuple are broken by the second.",
        ),
      },
    ],
  );
  CF(
    "A2.3",
    "Counter, defaultdict and deque",
    [
      K("from") + " collections " + K("import") + " Counter, defaultdict, deque",
      "Counter(words).most_common(2)",
      "by_len = defaultdict(list); by_len[len(w)].append(w)",
      "last5 = deque(maxlen=5)",
    ],
    [
      {
        ch: "Counter",
        c: "Counter counts and ranks; missing keys count as 0",
        hi: 1,
        out: "[('the', 4), ('a', 2)]",
      },
      { ch: "defaultdict", c: "defaultdict creates a value on first use: perfect for grouping", hi: 2 },
      {
        ch: "deque",
        c: "deque is fast at both ends; maxlen keeps only the newest",
        hi: 3,
        q: Q(
          "A deque(maxlen=5) holds 5 items. You append a sixth. What happens?",
          ["The oldest is dropped", "ValueError", "It grows to 6"],
          "maxlen makes it a rolling window.",
        ),
      },
    ],
  );
  F("A2.4", "Big-O: how work grows", [
    {
      ch: "O(1)",
      c: "Constant: a dict lookup doesn't care about size",
      t: "O(1)",
      b: "d[key], set membership",
    },
    { ch: "O(n)", c: "Linear: checking every item", t: "O(n)", b: "x in a_list, a for loop" },
    { ch: "O(n log n)", c: "Good sorting", t: "O(n log n)", b: "sorted()" },
    {
      ch: "O(n²)",
      c: "Nested loops over the same data",
      t: "O(n²)",
      b: "comparing every pair: 1,000 items → a million steps",
      lo: true,
      q: Q(
        "Checking 'is x in my list' inside a loop over the list is…",
        ["O(n²): use a set instead", "O(n)", "O(1)"],
        "n checks of O(n) each; a set makes each check O(1).",
      ),
    },
  ]);
  F("A2.5", "Stacks, queues and binary search", [
    {
      ch: "Stack",
      c: "Last in, first out",
      t: "stack",
      b: "list.append / list.pop: undo history, brackets matching",
    },
    {
      ch: "Queue",
      c: "First in, first out",
      t: "queue",
      b: "deque.append / deque.popleft (list.pop(0) is slow)",
    },
    {
      ch: "Linked list",
      c: "Cheap inserts, slow access",
      t: "nodes",
      b: "each node points at the next: the idea behind trees and graphs",
    },
    {
      ch: "Binary search",
      c: "Halve a sorted list each step",
      t: "bisect",
      b: "a million items in about 20 steps",
      lo: true,
      q: Q(
        "Why must the list be sorted for binary search?",
        ["To know which half to discard", "For speed only", "It needn't be"],
        "Comparing with the middle only tells you which half to keep if the data is ordered.",
      ),
    },
  ]);
  F("A2.P", "An LRU cache", [
    {
      ch: "Rule",
      c: "When full, evict the least recently used entry",
      t: "LRU",
      b: "capacity 3: get(a) makes a the newest; a fourth put evicts the oldest",
    },
    {
      ch: "O(1)",
      c: "A dict finds entries; a doubly linked list keeps the order",
      t: "structure",
      b: "move a node to the front on use; drop the tail on overflow",
    },
    {
      ch: "Shortcut",
      c: "OrderedDict gives both",
      t: "OrderedDict",
      b: "move_to_end(key) · popitem(last=False)",
      lo: true,
      q: Q(
        "What does popitem(last=False) remove?",
        ["The oldest entry", "The newest entry", "A random entry"],
        "last=False pops from the front: the least recently used.",
      ),
    },
  ]);
  CF(
    "A3.1",
    "Files and paths, safely",
    [
      K("from") + " pathlib " + K("import") + " Path",
      "p = Path('data') / 'notes.txt'",
      K("with") + " p.open(encoding='utf-8') " + K("as") + " f:",
      "    text = f.read()",
      "sorted(Path('data').glob('*.txt'))",
    ],
    [
      { ch: "Paths", c: "<code>/</code> joins path parts on every system", hi: 1 },
      {
        ch: "with",
        c: "with closes the file, even after an error",
        hi: 2,
        t: "encoding",
        b: "always say utf-8: the default differs between systems",
        q: Q(
          "Why pass encoding='utf-8'?",
          ["The default encoding differs by system", "It is faster", "Paths need it"],
          "Without it, the same file can read differently on Windows.",
        ),
      },
      { ch: "glob", c: "Find files by pattern", hi: 4 },
    ],
  );
  CF(
    "A3.2",
    "JSON for nested data, CSV for tables",
    [
      "json.dumps(order, default=str)",
      K("with") + " open('p.csv', newline='', encoding='utf-8') " + K("as") + " f:",
      "    " + K("for") + " row " + K("in") + " csv.DictReader(f): …",
    ],
    [
      {
        ch: "JSON",
        c: "JSON keeps nesting; default= converts types JSON lacks",
        hi: 0,
        t: "default=str",
        b: "a datetime becomes '2026-12-04 10:00:00'",
      },
      {
        ch: "CSV",
        c: "DictReader gives each row as a dict keyed by the header",
        hi: 2,
        t: "types",
        b: "every value is a str: convert numbers yourself",
        q: Q(
          "What type is row['price'] from DictReader?",
          ["str", "float", "int"],
          "CSV has no types; everything arrives as text.",
        ),
      },
    ],
  );
  CF(
    "A3.3",
    "Store aware datetimes in UTC",
    [
      K("from") + " datetime " + K("import") + " datetime, timezone",
      "now = datetime.now(timezone.utc)",
      "now.isoformat()",
      "now.astimezone(ZoneInfo('America/Toronto'))",
    ],
    [
      {
        ch: "Aware",
        c: "An aware datetime is a real moment",
        hi: 1,
        t: "naive vs aware",
        b: "naive values have no zone and can't be compared safely across zones",
      },
      { ch: "Store", c: "Store ISO 8601 in UTC", hi: 2, out: "2026-12-04T22:30:00+00:00" },
      {
        ch: "Display",
        c: "Convert only for display",
        hi: 3,
        out: "2026-12-04 17:30:00-05:00",
        q: Q(
          "Where should time zone conversion happen?",
          ["At display time", "When storing", "Never"],
          "Store one zone (UTC); convert at the edges.",
        ),
      },
    ],
  );
  CF(
    "A3.4",
    "Named groups and lazy quantifiers",
    [
      "m = re.fullmatch(r'(?P&lt;user&gt;\\w+)@(?P&lt;host&gt;[\\w.]+)', s)",
      "m['user'], m['host']",
      "re.findall(r'&lt;.+?&gt;', html)",
    ],
    [
      { ch: "Named groups", c: "Name the parts you capture", hi: 0 },
      { c: "Then read them by name", hi: 1, out: "('ada', 'example.com')" },
      {
        ch: "Lazy",
        c: "<code>+?</code> matches as little as possible",
        hi: 2,
        t: "greedy vs lazy",
        b: "&lt;.+&gt; would swallow everything from the first &lt; to the last &gt;",
        q: Q(
          "On '&lt;a&gt;&lt;b&gt;', what does &lt;.+&gt; match?",
          ["'&lt;a&gt;&lt;b&gt;'", "'&lt;a&gt;'", "Nothing"],
          "Greedy + takes as much as it can.",
        ),
      },
    ],
  );
  CF(
    "A3.5",
    "argparse builds the interface",
    [
      "p = argparse.ArgumentParser()",
      "p.add_argument('path')",
      "p.add_argument('--top', type=int, default=10)",
      "p.add_argument('-v', action='store_true')",
      "args = p.parse_args()",
    ],
    [
      { ch: "Positional", c: "A positional argument is required", hi: 1 },
      {
        ch: "Options",
        c: "Options have types and defaults",
        hi: 2,
        t: "type=int",
        b: "'--top 5' arrives as the int 5; '--top x' gives a clear error",
      },
      {
        ch: "Flags",
        c: "A flag is just on or off",
        hi: 3,
        q: Q(
          "What does --help show?",
          ["Usage text generated from your arguments", "Nothing unless you write it", "The source code"],
          "argparse writes help and error messages for you.",
        ),
      },
    ],
  );
  F("A3.6", "Loggers, handlers, formatters", [
    { ch: "Logger", c: "Code logs to a named logger", t: "logger", b: "log = logging.getLogger(__name__)" },
    {
      ch: "Handler",
      c: "Handlers decide where messages go",
      t: "handlers",
      b: "console for WARNING+, a file for DEBUG+",
    },
    {
      ch: "Formatter",
      c: "Formatters decide how they look",
      t: "format",
      b: "%(asctime)s %(levelname)s %(name)s: %(message)s",
    },
    {
      c: "Configure once, at the program's entry point",
      t: "rule",
      b: "libraries log; applications configure",
      lo: true,
      q: Q(
        "Who should call basicConfig?",
        ["The application's entry point", "Every module", "Each library"],
        "Configuring in libraries would fight the application's choices.",
      ),
    },
  ]);
  F("A3.P", "A log analyzer as a pipeline", [
    { ch: "Read", c: "Read lines lazily", t: "read", b: "for line in open(path)" },
    {
      ch: "Parse",
      c: "A regex with named groups turns lines into records",
      t: "parse",
      b: "convert the status to int and the time to datetime at once",
    },
    {
      ch: "Filter",
      c: "Keep what the options ask for",
      t: "filter",
      b: "generators chain, so memory stays flat",
    },
    {
      ch: "Summarise",
      c: "Count and report",
      t: "summarise",
      b: "Counter of status codes, top paths",
      lo: true,
      q: Q(
        "Why chain generators?",
        ["A 10 GB log uses little memory", "It is shorter", "Regex needs it"],
        "Each line flows through the stages and is then dropped.",
      ),
    },
  ]);
  CF(
    "A4.1",
    "Each instance holds its own data",
    [
      K("class") + " Account:",
      "    " + K("def") + " __init__(self, owner):",
      "        self.owner = owner",
      "        self.history = []",
      "a = Account('ada'); b = Account('bo')",
    ],
    [
      { ch: "self", c: "<code>__init__</code> stores data on the new object", hi: 2 },
      {
        ch: "Per instance",
        c: "Each object gets its own list",
        hi: 3,
        t: "rule",
        b: "put mutable state in __init__, never as a class attribute",
        q: Q(
          "Do a and b share history?",
          ["No: each __init__ made a new list", "Yes", "Only after a copy"],
          "self.history = [] runs once per object.",
        ),
      },
    ],
  );
  CF(
    "A4.2",
    "Dunder methods: repr, eq, hash",
    [
      "@dataclass(frozen=" + K("True") + ")",
      K("class") + " Point: x: int; y: int",
      "Point(1, 2)",
      "Point(1, 2) == Point(1, 2)",
      "{Point(1, 2): 'home'}",
    ],
    [
      { ch: "__repr__", c: "Always have a useful repr", hi: 2, out: "Point(x=1, y=2)" },
      { ch: "__eq__", c: "Equality by value", hi: 3, out: "True" },
      {
        ch: "__hash__",
        c: "Equal objects must hash equally to be dict keys",
        hi: 4,
        q: Q(
          "Why frozen=True here?",
          ["So the generated __hash__ is safe", "For speed", "To get __repr__"],
          "An object used as a key mustn't change, or its hash would lie.",
        ),
      },
    ],
  );
  F("A4.3", "Inheritance, the MRO and composition", [
    {
      ch: "Inherit",
      c: "A subclass specialises its parent",
      t: "class Admin(User)",
      b: "super().__init__(name) keeps the parent's setup",
    },
    {
      ch: "MRO",
      c: "The MRO decides which method is found first",
      t: "Admin.__mro__",
      b: "(Admin, User, object)",
    },
    {
      ch: "Compose",
      c: "Often, holding an object beats inheriting from it",
      t: "has-a",
      b: "a Car has an Engine; it isn't one",
      lo: true,
      q: Q(
        "Report needs to send email. Inherit from Mailer, or hold one?",
        ["Hold one", "Inherit", "Both"],
        "A report is not a mailer; composition keeps them independent.",
      ),
    },
  ]);
  CF(
    "A4.4",
    "Start public, add a property later",
    [
      K("class") + " Temp:",
      "    @property",
      "    " + K("def") + " celsius(self): " + K("return") + " self._c",
      "    @celsius.setter",
      "    " + K("def") + " celsius(self, v):",
      "        " + K("if") + " v &lt; -273.15: " + K("raise") + " ValueError(v)",
      "        self._c = v",
    ],
    [
      { ch: "Public", c: "Begin with a plain attribute", t: "first", b: "t.celsius = 20" },
      {
        ch: "Property",
        c: "Later, add validation without changing any caller",
        hi: 5,
        q: Q(
          "Do callers have to change t.celsius = 20?",
          ["No", "Yes, to t.set_celsius(20)", "Only for reading"],
          "A property keeps the attribute syntax while running your code.",
        ),
      },
      {
        ch: "Computed",
        c: "A property without a setter is read-only",
        t: "read-only",
        b: "@property def fahrenheit(self): return self._c * 9 / 5 + 32",
      },
    ],
  );
  CF(
    "A4.5",
    "Dataclasses, enums and protocols",
    [
      "@dataclass",
      K("class") + " Item: name: str; tags: list[str] = field(default_factory=list)",
      K("class") + " Colour(Enum): RED = 1; GREEN = 2",
      K("class") + " Drawable(Protocol):",
      "    " + K("def") + " draw(self) -&gt; " + K("None") + ": ...",
    ],
    [
      {
        ch: "dataclass",
        c: "@dataclass writes __init__, __repr__ and __eq__",
        hi: 1,
        t: "default_factory",
        b: "a fresh list per Item, avoiding the shared-default trap",
      },
      { ch: "Enum", c: "An Enum is a fixed set of named values", hi: 2 },
      {
        ch: "Protocol",
        c: "A Protocol describes what an object can do, checked by type checkers",
        hi: 4,
        q: Q(
          "Must a class inherit from Drawable to match it?",
          ["No, having draw() is enough", "Yes", "Only at run time"],
          "Protocols are structural: duck typing a type checker understands.",
        ),
      },
    ],
  );
  F("A4.P", "Library system: one place for the rules", [
    { ch: "Records", c: "Dataclasses hold the records", t: "data", b: "Book, Member, Loan" },
    {
      ch: "Rules",
      c: "One coordinating object enforces every rule",
      t: "Library",
      b: "checkout, return_book, fines: all checks live here",
    },
    {
      ch: "Errors",
      c: "A custom exception per rule, with a shared base",
      t: "exceptions",
      b: "LibraryError → NotAvailable, LimitReached",
    },
    {
      c: "Inject today's date so time-based rules can be tested",
      t: "testing",
      b: "Library(today=lambda: date(2026, 1, 15))",
      lo: true,
      q: Q(
        "Why inject the date?",
        ["Tests can control 'today'", "It is faster", "Dataclasses need it"],
        "A fixed date makes overdue rules testable.",
      ),
    },
  ]);
  /* ---------------- Track 2: A5 to A9 */
  F("A5.1", "How import finds and caches a module", [
    {
      ch: "Find",
      c: "Python searches sys.path, in order",
      t: "sys.path",
      b: "the script's folder first, then the standard library and site-packages",
    },
    {
      ch: "Run once",
      c: "The first import runs the module…",
      t: "first import",
      b: "its top-level code runs and the module object is created",
    },
    {
      ch: "Cache",
      c: "…and caches it in sys.modules",
      t: "sys.modules",
      b: "a second import just returns the cached module",
      q: Q(
        "A module prints 'hi' at the top. You import it twice. How many times is 'hi' printed?",
        ["Once", "Twice", "Never"],
        "Later imports reuse the cached module without running it again.",
      ),
    },
    {
      ch: "Packages",
      c: "A package is a folder with __init__.py",
      t: "relative imports",
      b: "from . import utils links siblings inside a package",
      lo: true,
    },
  ]);
  F("A5.2", "One virtual environment per project", [
    { ch: "Create", c: "Make an isolated environment", t: "create", b: "python -m venv .venv" },
    {
      ch: "Activate",
      c: "Activate it, then install into it",
      t: "install",
      b: "python -m pip install requests",
    },
    {
      ch: "Record",
      c: "Write down what you installed",
      t: "freeze",
      b: "pip freeze &gt; requirements.txt · lock files pin every exact version",
      q: Q(
        "Why not install everything globally?",
        ["Projects need different versions", "Global installs are slower", "pip refuses"],
        "Each project's dependencies stay separate and reproducible.",
      ),
    },
  ]);
  F("A5.3", "pyproject.toml to a wheel", [
    {
      ch: "Metadata",
      c: "pyproject.toml holds metadata, the build backend and tool settings",
      t: "[project]",
      b: "name, version, dependencies, requires-python",
    },
    {
      ch: "Build",
      c: "Build two kinds of distribution",
      t: "dist/",
      b: "a wheel (installs by copying) and an sdist (the source)",
    },
    {
      ch: "Scripts",
      c: "[project.scripts] creates commands",
      t: "entry point",
      b: 'logtool = "logtool.cli:main" → a logtool command',
      lo: true,
      q: Q(
        "Which installs faster?",
        ["A wheel", "An sdist", "Both the same"],
        "A wheel is already built; installing just copies files.",
      ),
    },
  ]);
  F("A5.4", "Small commits on short branches", [
    {
      ch: "Loop",
      c: "The everyday loop",
      t: "commit",
      b: "edit → git status → git add → git commit -m 'Fix date parsing'",
    },
    { ch: "Branch", c: "One branch per feature", t: "branch", b: "git switch -c feature/export" },
    {
      ch: "Review",
      c: "Merge through a reviewed pull request",
      t: "PR",
      b: "small changes are easier to review and to undo",
    },
    {
      c: "Hygiene files every project needs",
      t: "files",
      b: ".gitignore · LICENSE · README",
      lo: true,
      q: Q(
        "What belongs in .gitignore?",
        ["The .venv folder and build output", "Your source code", "The README"],
        "Generated and local files shouldn't be committed.",
      ),
    },
  ]);
  F("A5.P", "Ship it like a stranger will use it", [
    {
      ch: "Layout",
      c: "src layout, complete pyproject, an entry point",
      t: "structure",
      b: "src/logtool/ · tests/ · pyproject.toml",
    },
    {
      ch: "Version",
      c: "Read the version from installed metadata",
      t: "one source",
      b: "importlib.metadata.version('logtool')",
    },
    {
      ch: "Verify",
      c: "Install the wheel in a fresh environment and run it",
      t: "stranger test",
      b: "if it works there, it works for others",
      lo: true,
      q: Q(
        "Why test in a fresh environment?",
        ["It catches missing dependencies and files", "It is faster", "Wheels need it"],
        "Your own environment may hide things the package forgot to include.",
      ),
    },
  ]);
  CF(
    "A6.1",
    "Generators are lazy and single-use",
    [
      K("def") + " evens():",
      "    n = 0",
      "    " + K("while True") + ": " + K("yield") + " n; n += 2",
      "g = evens()",
      "next(g), next(g), next(g)",
    ],
    [
      { ch: "yield", c: "<code>yield</code> pauses and hands out a value", hi: 2 },
      { ch: "next", c: "Each next() resumes where it stopped", hi: 4, out: "(0, 2, 4)" },
      {
        ch: "Single use",
        c: "Once consumed, a generator is empty",
        t: "single-use",
        b: "list(g) twice: the second list is empty (for a finite generator)",
        q: Q(
          "Is an endless generator a problem?",
          ["No, values are made only when asked for", "Yes, it fills memory", "Yes, Python refuses"],
          "Laziness means only the values you take are ever computed.",
        ),
      },
    ],
  );
  CF(
    "A6.2",
    "Functions are values",
    [
      "ops = {'add': operator.add, 'mul': operator.mul}",
      "ops['mul'](3, 4)",
      "list(map(str.upper, ['a', 'b']))",
      "functools.reduce(operator.mul, [1, 2, 3, 4])",
    ],
    [
      { ch: "Store", c: "Store functions in a dict and call them later", hi: 1, out: "12" },
      {
        ch: "map",
        c: "map applies a function lazily",
        hi: 2,
        out: "['A', 'B']",
        t: "often clearer",
        b: "[s.upper() for s in items]",
      },
      {
        ch: "reduce",
        c: "reduce folds a sequence into one value",
        hi: 3,
        out: "24",
        q: Q(
          "What does reduce(operator.mul, [1, 2, 3, 4]) compute?",
          ["1 × 2 × 3 × 4 = 24", "10", "[1, 2, 6, 24]"],
          "It combines items pairwise from left to right.",
        ),
      },
    ],
  );
  CF(
    "A6.3",
    "A decorator wraps a function",
    [
      K("def") + " timed(func):",
      "    @functools.wraps(func)",
      "    " + K("def") + " wrapper(*a, **kw):",
      "        t = time.perf_counter(); r = func(*a, **kw)",
      "        print(func.__name__, time.perf_counter() - t); " + K("return") + " r",
      "    " + K("return") + " wrapper",
      "@timed",
      K("def") + " work(): …",
    ],
    [
      { ch: "@", c: "<code>@timed</code> means <code>work = timed(work)</code>", hi: 6 },
      {
        ch: "Wrapper",
        c: "The wrapper runs code around the original call",
        hi: 3,
        t: "closure",
        b: "wrapper remembers func from timed's scope",
      },
      {
        ch: "wraps",
        c: "functools.wraps keeps the original name and docstring",
        hi: 1,
        q: Q(
          "After decorating, what is work.__name__ without @wraps?",
          ["'wrapper'", "'work'", "'timed'"],
          "work now refers to the wrapper function; wraps copies the metadata back.",
        ),
      },
    ],
  );
  CF(
    "A6.4",
    "Context managers guarantee cleanup",
    [
      "@contextmanager",
      K("def") + " cd(path):",
      "    old = os.getcwd(); os.chdir(path)",
      "    " + K("try") + ": " + K("yield"),
      "    " + K("finally") + ": os.chdir(old)",
      K("with") + " cd('/tmp'): run()",
    ],
    [
      { ch: "Enter", c: "Code before yield is the setup (__enter__)", hi: 2 },
      { ch: "Body", c: "The with block runs at the yield", hi: 5 },
      {
        ch: "Exit",
        c: "finally restores the folder, however the block ends",
        hi: 4,
        q: Q(
          "run() raises. Is the old folder restored?",
          ["Yes", "No", "Only with except"],
          "try/finally around the yield always runs the cleanup.",
        ),
      },
    ],
  );
  CF(
    "A6.5",
    "itertools: lazy building blocks",
    [
      "list(itertools.pairwise([1, 4, 9]))",
      "list(itertools.batched('abcdefg', 3))",
      "[(k, len(list(g))) " + K("for") + " k, g " + K("in") + " itertools.groupby('aabbba')]",
    ],
    [
      { ch: "pairwise", c: "Neighbouring pairs", hi: 0, out: "[(1, 4), (4, 9)]" },
      { ch: "batched", c: "Fixed-size chunks", hi: 1, out: "[('a','b','c'), ('d','e','f'), ('g',)]" },
      {
        ch: "groupby",
        c: "groupby only groups <b>neighbours</b>",
        hi: 2,
        out: "[('a', 2), ('b', 3), ('a', 1)]",
        q: Q(
          "Why does 'a' appear twice?",
          ["The a's aren't next to each other: sort first", "A bug", "groupby counts twice"],
          "groupby starts a new group whenever the key changes.",
        ),
      },
    ],
  );
  CF(
    "A6.6",
    "Names point at objects",
    ["a = [1, 2]", "b = a", "b.append(3)", "a " + K("is") + " b, a == [1, 2, 3]", "b = [9]"],
    [
      { ch: "Binding", c: "Assignment makes b point at the same list", hi: 1 },
      { ch: "Mutation", c: "Mutation is seen through every name", hi: 2, out: "a is now [1, 2, 3]" },
      {
        ch: "is vs ==",
        c: "<code>is</code> checks identity; <code>==</code> checks value",
        hi: 3,
        out: "(True, True)",
      },
      {
        ch: "Rebinding",
        c: "Rebinding b changes only b",
        hi: 4,
        q: Q(
          "After b = [9], what is a?",
          ["[1, 2, 3]", "[9]", "[]"],
          "Rebinding points b elsewhere; a still points at the original list.",
        ),
      },
    ],
  );
  F("A6.P", "utilz: a library others can use", [
    {
      ch: "API",
      c: "Clear names, docstrings, hints and predictable edge cases",
      t: "functions",
      b: "chunked(items, n) · slugify(text) · retry(times)",
    },
    {
      ch: "Public",
      c: "Define the public API",
      t: "__all__",
      b: "re-export from __init__.py; everything else is internal",
    },
    {
      ch: "Doctests",
      c: "Examples in docstrings are tested",
      t: "docs",
      b: "they can't drift from the code",
      lo: true,
      q: Q(
        "What does __all__ control?",
        ["What `from utilz import *` exports", "Which functions can run", "Type checking"],
        "It lists the public names for star imports and documents intent.",
      ),
    },
  ]);
  CF(
    "A7.1",
    "Hints describe types; Python doesn't enforce them",
    [
      K("def") + " mean(xs: list[float]) -&gt; float: …",
      K("def") + " find(name: str) -&gt; User | " + K("None") + ": …",
      "mean(['a', 'b'])" + Cm("  # runs, and fails inside"),
    ],
    [
      { ch: "Hints", c: "Hints say what a function expects and returns", hi: 0 },
      {
        ch: "Optional",
        c: "<code>X | None</code> says it may return nothing",
        hi: 1,
        t: "unions",
        b: "the caller must handle None",
      },
      {
        ch: "Not enforced",
        c: "Python itself ignores them at run time",
        hi: 2,
        q: Q(
          "Does Python stop mean(['a', 'b']) because of the hint?",
          ["No; tools like mypy would flag it", "Yes", "Only in strict mode"],
          "Hints are for tools and readers, not the interpreter.",
        ),
      },
    ],
  );
  CF(
    "A7.2",
    "mypy finds bugs without running the code",
    [
      "user = find('ada')",
      "print(user.email)",
      K("if") + " user " + K("is not None") + ":",
      "    print(user.email)",
    ],
    [
      {
        ch: "The bug",
        c: "find may return None",
        hi: 1,
        t: "mypy",
        b: 'error: Item "None" of "User | None" has no attribute "email"',
      },
      {
        ch: "Narrowing",
        c: "A None check narrows the type",
        hi: 3,
        t: "after the check",
        b: "inside the if, mypy knows user is a User",
        q: Q(
          "When does mypy report this?",
          ["Before the program runs", "When find returns None", "Never"],
          "Static checking reads the code; nothing has to run.",
        ),
      },
    ],
  );
  F("A7.3", "Ruff: format and lint", [
    {
      ch: "Format",
      c: "A formatter fixes layout, so nobody argues about it",
      t: "ruff format",
      b: "spacing, quotes, line breaks",
    },
    {
      ch: "Lint",
      c: "A linter finds likely bugs",
      t: "ruff check",
      b: "unused imports, undefined names, mutable defaults",
    },
    {
      ch: "Fix",
      c: "--fix repairs the mechanical problems",
      t: "pyproject.toml",
      b: '[tool.ruff.lint] select = ["E", "F", "B", "I"]',
      lo: true,
      q: Q(
        "Which tool would catch an unused import?",
        ["The linter", "The formatter", "Both"],
        "Formatting only changes layout; linting understands the code.",
      ),
    },
  ]);
  F("A7.4", "Docstrings that help", [
    {
      ch: "Summary",
      c: "First line: one imperative sentence",
      t: "first line",
      b: '"Return the mean of the values."',
    },
    {
      ch: "Details",
      c: "Document arguments, return value and errors",
      t: "sections",
      b: "Args · Returns · Raises (pick one style and keep to it)",
    },
    {
      ch: "Examples",
      c: "Doctests keep examples correct",
      t: "&gt;&gt;&gt; mean([1, 2, 3])",
      b: "2.0",
      lo: true,
      q: Q(
        "What makes a docstring example trustworthy?",
        ["It runs as a doctest", "It is short", "It uses print"],
        "Tested examples fail when the code changes, so they can't go stale.",
      ),
    },
  ]);
  F("A7.P", "Raising the bar in passes", [
    { ch: "Format", c: "Pass 1: format everything", t: "1", b: "one big mechanical commit" },
    { ch: "Lint", c: "Pass 2: fix the lint findings", t: "2", b: "real bugs often hide among them" },
    {
      ch: "Types",
      c: "Pass 3: strict mypy, with narrow named overrides for old code",
      t: "3",
      b: "many None errors are fixed by changing the design, not by casts",
    },
    {
      ch: "Docs",
      c: "Pass 4: docstrings for the public API",
      t: "4",
      b: "and a README that matches",
      lo: true,
      q: Q(
        "Why separate passes?",
        ["Each change is easy to review", "Tools require an order", "It is faster to run"],
        "Mixing formatting with real fixes hides the fixes in noise.",
      ),
    },
  ]);
  CF(
    "A8.1",
    "pytest: plain assert, detailed output",
    [
      K("def") + " test_total():",
      "    " + K("assert") + " total([2, 3]) == 5",
      K("def") + " test_bad():",
      "    " + K("with") + " pytest.raises(ValueError, match='empty'):",
      "        total([])",
    ],
    [
      { ch: "Discover", c: "pytest finds test_* functions", hi: 0 },
      {
        ch: "assert",
        c: "A plain assert; on failure pytest shows both sides",
        hi: 1,
        t: "failure",
        b: "assert 4 == 5 · where 4 = total([2, 3])",
      },
      {
        ch: "raises",
        c: "Check errors and their messages",
        hi: 3,
        q: Q(
          "When does the raises test fail?",
          ["If no ValueError, or the message lacks 'empty'", "Never", "Always"],
          "pytest.raises requires the exception, and match checks its message.",
        ),
      },
    ],
  );
  CF(
    "A8.2",
    "Fixtures arrive by parameter name",
    [
      "@pytest.fixture",
      K("def") + " db(tmp_path):",
      "    conn = connect(tmp_path / 't.db')",
      "    " + K("yield") + " conn",
      "    conn.close()",
      K("def") + " test_add(db): …",
    ],
    [
      { ch: "Request", c: "A test asks for a fixture by naming it", hi: 5 },
      {
        ch: "Setup",
        c: "Code before yield sets up",
        hi: 2,
        t: "tmp_path",
        b: "a fresh temporary folder per test",
      },
      {
        ch: "Teardown",
        c: "Code after yield cleans up, pass or fail",
        hi: 4,
        q: Q(
          "The test fails. Is the connection closed?",
          ["Yes", "No", "Only with a finally"],
          "yield fixtures always run their teardown.",
        ),
      },
    ],
  );
  CF(
    "A8.3",
    "Mocks stand in for the slow parts",
    [
      "fake = Mock()",
      "fake.get.return_value = {'temp': 21}",
      "report(fake)",
      "fake.get.assert_called_once_with('/weather')",
    ],
    [
      { ch: "Script", c: "Tell the mock what to return", hi: 1 },
      {
        ch: "Use",
        c: "The code under test calls it like the real client",
        hi: 2,
        t: "no network",
        b: "fast and repeatable",
      },
      {
        ch: "Check",
        c: "Assert how it was called",
        hi: 3,
        q: Q(
          "What does side_effect=TimeoutError do?",
          ["Makes the call raise", "Returns the class", "Nothing"],
          "side_effect lets a mock raise or compute its result.",
        ),
      },
    ],
  );
  F("A8.4", "Coverage and property-based tests", [
    {
      ch: "Coverage",
      c: "Coverage shows lines no test ran",
      t: "coverage",
      b: "read the missing lines: they show untested behaviour",
    },
    {
      ch: "Properties",
      c: "Hypothesis generates inputs for a rule that must always hold",
      t: "property",
      b: "decode(encode(s)) == s for every string s",
    },
    {
      c: "When a property fails, Hypothesis shrinks the input to the smallest failing case",
      t: "shrinking",
      b: "e.g. the empty string, or '\\x00'",
      lo: true,
      q: Q(
        "Does 100% coverage mean no bugs?",
        ["No, only that every line ran", "Yes", "Only with Hypothesis"],
        "Coverage measures execution, not correctness.",
      ),
    },
  ]);
  F("A8.5", "Red, green, refactor", [
    { ch: "Red", c: "Write one small failing test", t: "red", b: "test_empty_string_is_zero" },
    { ch: "Green", c: "Make it pass with the simplest code", t: "green", b: "return 0" },
    {
      ch: "Refactor",
      c: "Clean up while the tests stay green",
      t: "refactor",
      b: "then the next test forces the next idea",
      lo: true,
      q: Q(
        "Why the simplest code first?",
        ["The next test then forces the real logic", "Laziness", "It is faster to run"],
        "Each test adds one requirement, so the design grows only as needed.",
      ),
    },
  ]);
  F("A8.P", "A test suite and CI", [
    {
      ch: "Layout",
      c: "tests/ mirrors src/; shared fixtures in conftest.py",
      t: "structure",
      b: "factory fixtures build test data",
    },
    {
      ch: "What",
      c: "Test rules, boundaries, errors and round trips",
      t: "cases",
      b: "the cheapest level that proves each rule",
    },
    {
      ch: "CI",
      c: "Every push runs lint, types and tests",
      t: "pipeline",
      b: "a red check blocks the merge",
      lo: true,
      q: Q(
        "Where do fixtures used by several test files go?",
        ["conftest.py", "Each test file", "src/"],
        "pytest loads conftest.py fixtures automatically for that folder.",
      ),
    },
  ]);
  F("A9.1", "Measure first", [
    {
      ch: "timeit",
      c: "timeit for small snippets: take the minimum of repeats",
      t: "timeit",
      b: "python -m timeit \"'-'.join(map(str, range(100)))\"",
    },
    {
      ch: "cProfile",
      c: "cProfile for whole programs",
      t: "cProfile",
      b: "sort by cumtime to find the expensive calls",
    },
    {
      c: "Change one thing, then measure again",
      t: "loop",
      b: "measure → change → measure",
      lo: true,
      q: Q(
        "Why the minimum of repeated timings?",
        ["Other work on the machine only adds time", "It is the average", "timeit requires it"],
        "Noise only slows a run, so the fastest is closest to the true cost.",
      ),
    },
  ]);
  F("A9.2", "Threads and the GIL", [
    {
      ch: "Shared memory",
      c: "Threads share memory",
      t: "threads",
      b: "cheap to start, easy to share data, easy to race",
    },
    {
      ch: "GIL",
      c: "Only one thread runs Python bytecode at a time",
      t: "the GIL",
      b: "but it is released while waiting for I/O",
    },
    {
      ch: "Pools",
      c: "Thread pools speed up I/O-bound work",
      t: "ThreadPoolExecutor",
      b: "fetch 20 URLs at once",
      lo: true,
      q: Q(
        "Will threads speed up a CPU-heavy loop in pure Python?",
        ["No, the GIL serialises it", "Yes, linearly", "Only on Linux"],
        "CPU-bound Python code needs processes (or a free-threaded build).",
      ),
    },
  ]);
  F("A9.3", "Processes for CPU-bound work", [
    {
      ch: "Processes",
      c: "One interpreter per core sidesteps the GIL",
      t: "ProcessPoolExecutor",
      b: "pool.map(crunch, chunks)",
    },
    {
      ch: "Pickling",
      c: "Arguments and results are pickled between processes",
      t: "cost",
      b: "keep them small and picklable",
    },
    {
      ch: "Guard",
      c: "Guard the entry point",
      t: "if __name__ == '__main__':",
      b: "child processes import your module again",
      lo: true,
      q: Q(
        "Why the __main__ guard?",
        ["So children don't start pools of their own", "For speed", "It is optional style"],
        "On spawn platforms each child re-imports the module.",
      ),
    },
  ]);
  CF(
    "A9.4",
    "asyncio: one thread, many waits",
    [
      K("async def") + " fetch(url):",
      "    " + K("await") + " asyncio.sleep(1)  " + Cm("# stands for network time"),
      "    " + K("return") + " url",
      K("async def") + " main():",
      "    " + K("return await") + " asyncio.gather(fetch('a'), fetch('b'), fetch('c'))",
    ],
    [
      { ch: "await", c: "A coroutine pauses at await, letting others run", hi: 1 },
      {
        ch: "gather",
        c: "gather runs them concurrently",
        hi: 4,
        out: "['a', 'b', 'c'] after about 1 s",
        q: Q(
          "Three 1-second waits with gather take about…",
          ["1 s", "3 s", "0 s"],
          "The waits overlap on one thread.",
        ),
      },
      {
        ch: "TaskGroup",
        c: "TaskGroup does the same and cancels siblings if one fails",
        t: "TaskGroup",
        b: "async with asyncio.TaskGroup() as tg: tg.create_task(…)",
      },
    ],
  );
  F("A9.5", "Choosing a concurrency model", [
    {
      ch: "Ask",
      c: "What does the program wait for?",
      t: "question",
      b: "the network or disk (I/O), or the CPU?",
    },
    {
      ch: "I/O",
      c: "I/O-bound",
      t: "threads or asyncio",
      b: "threads for blocking libraries; asyncio for many connections",
    },
    {
      ch: "CPU",
      c: "CPU-bound",
      t: "processes",
      b: "or NumPy and other libraries that work outside the GIL",
      lo: true,
      q: Q(
        "A tool resizes 10,000 images. Which model?",
        ["Processes", "asyncio", "Threads"],
        "Resizing is computation, so use several cores.",
      ),
    },
  ]);
  F("A9.P", "One interface, three implementations", [
    {
      ch: "Interface",
      c: "check_sites(urls) → results",
      t: "contract",
      b: "same input, same output, whatever runs inside",
    },
    {
      ch: "Versions",
      c: "Sequential, threads, asyncio",
      t: "implementations",
      b: "tests guarantee identical results",
    },
    {
      ch: "Robust",
      c: "Timeouts and error results keep one bad site from stopping the rest",
      t: "errors",
      b: "Result(url, ok=False, error='timeout')",
      lo: true,
      q: Q(
        "Why test that all three agree?",
        ["Speed changes must not change results", "To compare timings", "CI needs three"],
        "The faster versions are only useful if they're correct.",
      ),
    },
  ]);
  /* ---------------- Track 2: A10 to A15 */
  F("A10.1", "Calling an API like a professional", [
    {
      ch: "Request",
      c: "Method, URL, headers, body",
      t: "request",
      b: "GET /users/42 · Accept: application/json",
    },
    { ch: "Response", c: "Status, headers, body", t: "response", b: '200 OK · {"id": 42, "name": "Ada"}' },
    {
      ch: "Safety",
      c: "Always a timeout; raise_for_status for errors",
      t: "requests",
      b: "requests.get(url, timeout=10).raise_for_status()",
    },
    {
      ch: "Retries",
      c: "Retry only transient failures, waiting longer each time",
      t: "backoff",
      b: "1 s, 2 s, 4 s … for 503 and timeouts, never for 404",
      lo: true,
      q: Q(
        "Should you retry a 404?",
        ["No, it won't fix itself", "Yes, three times", "Only with backoff"],
        "Retries help with temporary problems like 503s and timeouts.",
      ),
    },
  ]);
  CF(
    "A10.2",
    "JOIN, GROUP BY and HAVING",
    [
      "SELECT c.name, COUNT(o.id) AS orders",
      "FROM customers c JOIN orders o ON o.customer_id = c.id",
      "GROUP BY c.id",
      "HAVING COUNT(o.id) &gt;= 3",
    ],
    [
      {
        ch: "JOIN",
        c: "JOIN pairs each order with its customer",
        hi: 1,
        t: "foreign key",
        b: "orders.customer_id points at customers.id",
      },
      { ch: "GROUP BY", c: "GROUP BY makes one row per customer", hi: 2 },
      {
        ch: "HAVING",
        c: "HAVING filters the groups (WHERE filters rows)",
        hi: 3,
        q: Q(
          "Which clause can test COUNT(o.id)?",
          ["HAVING", "WHERE", "ON"],
          "Counts exist only after grouping, which is what HAVING sees.",
        ),
      },
    ],
  );
  CF(
    "A10.3",
    "A FastAPI route validates its input",
    [
      K("class") + " NoteIn(BaseModel): title: str; body: str = ''",
      "@app.post('/notes', status_code=201)",
      K("def") + " create(note: NoteIn) -&gt; Note: …",
    ],
    [
      { ch: "Model", c: "A Pydantic model describes the body", hi: 0 },
      {
        ch: "Route",
        c: "Type hints map parameters to path, query and body",
        hi: 2,
        t: "docs",
        b: "/docs is generated from these hints",
      },
      {
        ch: "Validation",
        c: "Bad input never reaches your code",
        t: "422",
        b: "missing title → 422 with a description of the problem",
        q: Q(
          "A request has no title. What happens?",
          ["FastAPI answers 422 with details", "create() runs with title=None", "500 error"],
          "Validation happens before your function is called.",
        ),
      },
    ],
  );
  CF(
    "A10.4",
    "Sessions are units of work",
    [
      K("with") + " Session(engine) " + K("as") + " s:",
      "    s.add(Note(title='Hi', owner_id=1))",
      "    s.commit()",
      "    notes = s.scalars(select(Note).where(Note.owner_id == 1)).all()",
    ],
    [
      { ch: "Session", c: "A session collects changes…", hi: 1 },
      {
        ch: "Commit",
        c: "…and commit writes them in one transaction",
        hi: 2,
        q: Q(
          "An error happens before commit. Is the note saved?",
          ["No", "Yes", "Half of it"],
          "Uncommitted changes are rolled back.",
        ),
      },
      {
        ch: "select",
        c: "Queries are built with select() and run in the session",
        hi: 3,
        t: "models",
        b: "Mapped columns and relationships map tables to classes",
      },
    ],
  );
  F("A10.5", "Configuration, secrets and containers", [
    {
      ch: "Config",
      c: "Configuration lives in the environment",
      t: "Settings",
      b: "one typed class reads and validates DATABASE_URL, DEBUG …",
    },
    {
      ch: "Secrets",
      c: "Never committed, never logged",
      t: "SecretStr",
      b: "printing it shows '**********'",
    },
    {
      ch: "Docker",
      c: "An image packages the app and its dependencies",
      t: "Dockerfile",
      b: "copy requirements first, code last, so rebuilds are quick",
      lo: true,
      q: Q(
        "Why copy requirements.txt before the code?",
        [
          "The install layer is cached until requirements change",
          "Docker needs that order",
          "Smaller images",
        ],
        "Code changes often; dependencies rarely.",
      ),
    },
  ]);
  F("A10.P", "Notes API: authentication and authorization", [
    {
      ch: "Who",
      c: "Authentication: who is calling?",
      t: "login",
      b: "hashed passwords → a token → a current_user dependency",
    },
    {
      ch: "What",
      c: "Authorization: what may they touch?",
      t: "ownership",
      b: "every query filters by owner_id",
    },
    {
      ch: "Others' notes",
      c: "Someone else's note answers 404, not 403",
      t: "privacy",
      b: "don't even reveal that it exists",
      lo: true,
      q: Q(
        "Why 404 instead of 403 for another user's note?",
        ["It doesn't reveal the note exists", "403 is deprecated", "It is shorter"],
        "A 403 would confirm the ID is valid.",
      ),
    },
  ]);
  F("A10B.1", "End-to-end tests in a real browser", [
    {
      ch: "E2E",
      c: "Test what users actually see",
      t: "scope",
      b: "click, type, read the page: in a real browser",
    },
    {
      ch: "page",
      c: "pytest-playwright gives each test a fresh tab",
      t: "fixture",
      b: "def test_login(page): page.goto(url)",
    },
    {
      ch: "Server",
      c: "Start the app under test from a fixture",
      t: "live server",
      b: "the tests own the app's lifecycle",
      lo: true,
      q: Q(
        "Why a fresh page per test?",
        ["Tests can't affect each other", "It is faster", "Playwright requires it"],
        "Isolation makes failures point at one test.",
      ),
    },
  ]);
  CF(
    "A10B.2",
    "Locate like a user; assert and wait",
    [
      "page.get_by_role('button', name='Save').click()",
      "page.get_by_label('Email').fill('ada@x.org')",
      "expect(page.get_by_text('Saved')).to_be_visible()",
    ],
    [
      {
        ch: "Role",
        c: "Find elements by role and accessible name",
        hi: 0,
        t: "locators",
        b: "lazy descriptions, resolved when used",
      },
      { ch: "Label", c: "Fill fields by their label", hi: 1 },
      {
        ch: "expect",
        c: "Web-first assertions wait for the condition",
        hi: 2,
        q: Q(
          "Does expect(...).to_be_visible() need a sleep before it?",
          ["No, it retries until a timeout", "Yes", "Only in CI"],
          "Auto-waiting removes most flaky sleeps.",
        ),
      },
    ],
  );
  F("A10B.3", "Fixtures, data and page objects", [
    {
      ch: "Reset",
      c: "An autouse fixture resets state before every test",
      t: "isolation",
      b: "each test stands alone",
    },
    {
      ch: "Page objects",
      c: "Page objects hold locators and actions",
      t: "LoginPage",
      b: "login(user, pw); the test keeps the assertions",
    },
    {
      ch: "Data",
      c: "Seed data through the API, not the UI",
      t: "speed",
      b: "only the behaviour under test goes through the browser",
      lo: true,
      q: Q(
        "Where do the assertions live?",
        ["In the tests", "In the page objects", "In fixtures"],
        "Page objects describe the page; tests decide what must be true.",
      ),
    },
  ]);
  F("A10B.4", "API tests in the same suite", [
    {
      ch: "Request",
      c: "APIRequestContext calls endpoints without a browser",
      t: "api",
      b: "request.post('/notes', data={...})",
    },
    {
      ch: "Check",
      c: "Status, body and error messages for each documented case",
      t: "cases",
      b: "201 created · 422 missing title · 401 no token",
    },
    {
      c: "Fast API tests cover the rules; a few browser tests cover the journeys",
      t: "balance",
      b: "the cheapest test that proves each rule",
      lo: true,
      q: Q(
        "A validation rule: test it in the browser or via the API?",
        ["The API: cheaper and faster", "The browser", "Both always"],
        "Prove rules at the cheapest level; keep browser tests for user journeys.",
      ),
    },
  ]);
  F("A10B.5", "Debugging failures and CI", [
    {
      ch: "Trace",
      c: "A trace records actions, DOM snapshots, network and console",
      t: "trace",
      b: "playwright show-trace trace.zip",
    },
    {
      ch: "On failure",
      c: "Keep traces, screenshots and video only when a test fails",
      t: "settings",
      b: "--tracing retain-on-failure",
    },
    {
      ch: "CI",
      c: "Run headless in CI, on the browsers you support",
      t: "pipeline",
      b: "upload traces as artifacts",
      lo: true,
      q: Q(
        "Why keep traces only on failure?",
        ["They're large; passing tests don't need them", "They slow tests", "CI forbids them"],
        "You only need to replay what went wrong.",
      ),
    },
  ]);
  F("A10B.P", "Testing a shift board", [
    {
      ch: "Plan",
      c: "Each rule at the cheapest level that proves it",
      t: "pyramid",
      b: "unit for rules · API for contracts · a few browser journeys",
    },
    {
      ch: "Boundaries",
      c: "Parametrized tables pin down the edges",
      t: "boundaries",
      b: "8 h ok · 8 h 1 min overtime · 12 h maximum",
    },
    {
      ch: "Money",
      c: "Property tests guard money calculations",
      t: "properties",
      b: "pay is never negative; splitting never loses a cent",
      lo: true,
      q: Q(
        "Where should '8 h 1 min is overtime' be tested?",
        ["A unit test", "A browser test", "Manually"],
        "A pure rule is cheapest to prove with a unit test.",
      ),
    },
  ]);
  CF(
    "A11.1",
    "NumPy: whole arrays at once",
    ["a = np.array([3, 8, 1, 9])", "a * 2", "a[a &gt; 2]", "a.mean(), a.max()"],
    [
      {
        ch: "Vectorise",
        c: "Operations apply to every element, in compiled code",
        hi: 1,
        out: "array([ 6, 16,  2, 18])",
      },
      {
        ch: "Masks",
        c: "A comparison makes a boolean mask; indexing with it filters",
        hi: 2,
        out: "array([3, 8, 9])",
        q: Q(
          "What is a > 2?",
          ["array([True, True, False, True])", "True", "[3, 8, 9]"],
          "Comparisons are element-wise too; the mask then selects.",
        ),
      },
      { ch: "Aggregate", c: "Aggregates summarise in one call", hi: 3, out: "(5.25, 9)" },
    ],
  );
  CF(
    "A11.2",
    "pandas: select, clean, group",
    [
      "df = pd.read_csv('sales.csv')",
      "df['price'] = pd.to_numeric(df['price'], errors='coerce')",
      "df[df['region'] == 'East']",
      "df.groupby('region')['price'].sum()",
    ],
    [
      { ch: "Load", c: "A DataFrame is a labelled table", hi: 0 },
      { ch: "Clean", c: "Fix types first; bad values become NaN on purpose", hi: 1 },
      { ch: "Select", c: "A boolean mask selects rows", hi: 2 },
      {
        ch: "Group",
        c: "groupby summarises per category",
        hi: 3,
        q: Q(
          "What does errors='coerce' do with 'n/a'?",
          ["Turns it into NaN", "Raises", "Keeps the text"],
          "Coercing makes unparseable values missing, so you decide how to handle them.",
        ),
      },
    ],
  );
  F("A11.3", "A chart that answers a question", [
    {
      ch: "Kind",
      c: "Match the chart to the question",
      t: "choose",
      b: "trend → line · compare → bar · distribution → histogram or box · relationship → scatter",
    },
    {
      ch: "Title",
      c: "Let the title state the finding",
      t: "title",
      b: '"Sales doubled after the March launch"',
    },
    {
      ch: "Clean",
      c: "Label axes with units; remove clutter",
      t: "axes",
      b: "fig, ax = plt.subplots(); ax.set_ylabel('sales ($k)')",
      lo: true,
      q: Q(
        "Which chart compares five regions' totals?",
        ["Bar", "Line", "Scatter"],
        "Bars compare categories.",
      ),
    },
  ]);
  F("A11.P", "A dataset report pipeline", [
    {
      ch: "Questions",
      c: "Start with concrete questions",
      t: "1",
      b: "each answered with a number and a chart",
    },
    {
      ch: "Pipeline",
      c: "get → clean → analyse → report, one function each",
      t: "2",
      b: "the raw data file is never edited",
    },
    {
      ch: "Rerun",
      c: "The whole report regenerates from one command",
      t: "3",
      b: "new data next month? run it again",
      lo: true,
      q: Q(
        "Why never edit the raw data?",
        ["So the cleaning steps are recorded and repeatable", "It's read-only", "pandas can't write"],
        "Every change lives in code, which can be rerun and reviewed.",
      ),
    },
  ]);
  F("A14.1", "Sorting and searching costs", [
    {
      ch: "Big-O",
      c: "How work grows with input",
      t: "growth",
      b: "O(1) · O(log n) · O(n) · O(n log n) · O(n²)",
    },
    {
      ch: "Membership",
      c: "Sets and dicts answer 'is it there?' in O(1)",
      t: "lookup",
      b: "lists need O(n)",
    },
    {
      ch: "Sorting",
      c: "Merge sort and Timsort are O(n log n)",
      t: "sorted()",
      b: "then bisect finds things in O(log n)",
      lo: true,
      q: Q(
        "1,000,000 sorted items: how many binary-search steps, roughly?",
        ["20", "1,000", "500,000"],
        "log2 of a million is about 20.",
      ),
    },
  ]);
  F("A14.2", "Trees and heaps", [
    {
      ch: "BST",
      c: "Smaller values go left, larger right",
      t: "binary search tree",
      b: "a lookup follows one path: O(height)",
    },
    {
      ch: "Balance",
      c: "Inserting sorted data makes a tall, slow tree",
      t: "balance",
      b: "balanced trees keep height near log2(n)",
    },
    {
      ch: "Heap",
      c: "A heap always knows its smallest item",
      t: "heapq",
      b: "push and pop in O(log n): priority queues",
      lo: true,
      q: Q(
        "You insert 1, 2, 3, 4, 5 into a plain BST. What shape is it?",
        ["A straight line to the right", "Balanced", "Empty"],
        "Each new value is larger, so it always goes right.",
      ),
    },
  ]);
  F("A14.3", "Which model for which work", [
    {
      ch: "GIL",
      c: "One thread runs Python bytecode at a time",
      t: "GIL",
      b: "released while waiting for I/O",
    },
    {
      ch: "Waiting",
      c: "Threads and asyncio help when the program waits",
      t: "I/O-bound",
      b: "network, disk",
    },
    {
      ch: "Computing",
      c: "Processes help when it computes",
      t: "CPU-bound",
      b: "pools pickle arguments and results",
      lo: true,
      q: Q(
        "Parsing 1,000 large files already on disk is mostly…",
        ["CPU-bound: use processes", "I/O-bound: use asyncio", "Neither"],
        "Parsing is computation once the bytes are read.",
      ),
    },
  ]);
  F("A14.4", "The packaging tool landscape", [
    {
      ch: "Declare",
      c: "pyproject.toml declares the project",
      t: "standard",
      b: "every modern tool reads it",
    },
    { ch: "Lock", c: "A lock file pins every exact version", t: "lock", b: "the same install everywhere" },
    {
      ch: "Tools",
      c: "uv, Poetry, PDM and Pipenv combine environments, installing and locking",
      t: "choice",
      b: "pick one per project and use it consistently",
      lo: true,
      q: Q(
        "What does a lock file add over pyproject.toml?",
        ["Exact versions of every dependency", "The project name", "Test settings"],
        "pyproject lists ranges; the lock pins what was actually resolved.",
      ),
    },
  ]);
  F("A14.5", "Docs, types and tooling", [
    {
      ch: "Docstrings",
      c: "Docstrings feed help(), editors, Sphinx and MkDocs",
      t: "docs",
      b: "one style, kept consistently",
    },
    { ch: "doctest", c: "doctest keeps examples honest", t: "examples", b: "examples that run" },
    {
      ch: "Types",
      c: "mypy, pyright and pyre find type errors",
      t: "checkers",
      b: "run them in CI next to the tests",
      lo: true,
      q: Q(
        "What do type checkers need from you?",
        ["Type hints", "Docstrings", "Tests"],
        "They read annotations to know what types are expected.",
      ),
    },
  ]);
  F("A14.6", "WSGI, ASGI and the frameworks", [
    { ch: "WSGI", c: "Synchronous frameworks", t: "WSGI", b: "Django · Flask · Pyramid" },
    { ch: "ASGI", c: "Async frameworks", t: "ASGI", b: "FastAPI · Starlette · Sanic · aiohttp" },
    {
      ch: "Choose",
      c: "Batteries included, or pick your parts",
      t: "trade-off",
      b: "Django gives admin, ORM, auth; Flask and FastAPI let you choose",
      lo: true,
      q: Q(
        "Which interface supports WebSockets and async views natively?",
        ["ASGI", "WSGI", "CGI"],
        "ASGI was designed for async and long-lived connections.",
      ),
    },
  ]);
  F("A14.7", "What recent Python versions added", [
    {
      ch: "3.12",
      c: "Python 3.12",
      t: "3.12",
      b: "type aliases · def f[T] generics · itertools.batched · @override",
    },
    {
      ch: "3.13",
      c: "Python 3.13",
      t: "3.13",
      b: "a new REPL · copy.replace · @deprecated · experimental free-threading",
    },
    {
      ch: "3.14",
      c: "Python 3.14",
      t: "3.14",
      b: "template strings (t-strings) · deferred annotations",
      lo: true,
      q: Q("Which version added itertools.batched?", ["3.12", "3.10", "3.14"], "batched arrived in 3.12."),
    },
  ]);
  CF(
    "A15.1",
    "LEFT JOIN, HAVING, indexes, transactions",
    [
      "SELECT c.name, COUNT(o.id)",
      "FROM customers c LEFT JOIN orders o ON o.customer_id = c.id",
      "GROUP BY c.id HAVING COUNT(o.id) = 0",
      "CREATE INDEX idx_orders_customer ON orders(customer_id)",
    ],
    [
      {
        ch: "LEFT JOIN",
        c: "LEFT JOIN keeps customers with no orders",
        hi: 1,
        t: "unmatched rows",
        b: "their order columns are NULL",
      },
      {
        ch: "HAVING",
        c: "HAVING filters groups: here, customers who never ordered",
        hi: 2,
        q: Q(
          "With a plain JOIN, would customers without orders appear?",
          ["No", "Yes", "With NULLs"],
          "An inner join drops rows that have no match.",
        ),
      },
      {
        ch: "Index",
        c: "An index makes lookups by customer fast",
        hi: 3,
        t: "transactions",
        b: "BEGIN … COMMIT: all of it happens, or none",
      },
    ],
  );
  F("A15.2", "Passwords, sessions and tokens", [
    {
      ch: "Hashes",
      c: "Store salted, slow, one-way hashes",
      t: "passwords",
      b: "argon2 or scrypt; compare in constant time",
    },
    {
      ch: "Sessions",
      c: "Sessions keep state on the server",
      t: "cookie",
      b: "the browser holds only a random session id",
    },
    {
      ch: "Tokens",
      c: "Tokens carry signed state to the client",
      t: "JWT",
      b: "signed, not encrypted: never put secrets inside",
      lo: true,
      q: Q(
        "Can a user read the contents of a signed token?",
        ["Yes, signing only prevents changes", "No", "Only admins"],
        "A signature detects tampering; it doesn't hide the data.",
      ),
    },
  ]);
  F("A15.3", "Debugging with a method", [
    {
      ch: "Reproduce",
      c: "Reproduce the bug reliably",
      t: "1",
      b: "a failing test is the best reproduction",
    },
    {
      ch: "Narrow",
      c: "Narrow it down",
      t: "2",
      b: "breakpoint() and pdb; logging; git bisect between a good and a bad commit",
    },
    { ch: "Hypothesise", c: "Form one hypothesis, test it", t: "3", b: "change one thing at a time" },
    {
      ch: "Fix",
      c: "Fix it and keep the test",
      t: "4",
      b: "so the bug can't come back",
      lo: true,
      q: Q(
        "A bug appeared somewhere in the last 200 commits. How many tests does git bisect need?",
        ["About 8", "200", "100"],
        "Each step halves the range: log2(200) ≈ 8.",
      ),
    },
  ]);
  F("A15.4", "Config, Docker and deployment", [
    {
      ch: "Config",
      c: "Config comes from the environment and is checked at start-up",
      t: "fail fast",
      b: "a missing DATABASE_URL stops the app with a clear message",
    },
    {
      ch: "Image",
      c: "A Dockerfile builds a repeatable image",
      t: "layers",
      b: "least-changed layers first, so rebuilds are quick",
    },
    {
      ch: "Deploy",
      c: "Health checks and logs to stdout",
      t: "run",
      b: "the platform restarts the app when the health check fails",
      lo: true,
      q: Q(
        "Why validate config at start-up?",
        ["Fail immediately instead of at 3 a.m.", "It is faster", "Docker needs it"],
        "Problems show up when you deploy, not when a rare code path runs.",
      ),
    },
  ]);
  F("A15.5", "Branches, pull requests and review", [
    {
      ch: "Small",
      c: "Small branches, small PRs, merged quickly",
      t: "flow",
      b: "fewer conflicts, easier review",
    },
    {
      ch: "Messages",
      c: "Commit messages explain what and why",
      t: "message",
      b: '"Fix rounding in invoice totals (cents were truncated)"',
    },
    {
      ch: "Conflicts",
      c: "A conflict means two edits to the same lines",
      t: "resolve",
      b: "edit, test, git add, continue",
    },
    {
      ch: "Review",
      c: "Review for correctness and clarity, kindly",
      t: "review",
      b: "ask questions; suggest, don't command",
      lo: true,
      q: Q(
        "What does a merge conflict mean?",
        ["Two branches changed the same lines", "Git is broken", "A test failed"],
        "Git can't decide which edit to keep, so it asks you.",
      ),
    },
  ]);
  F("A15.6", "System design: rough numbers first", [
    {
      ch: "Scale out",
      c: "Stateless app servers scale by adding more",
      t: "app tier",
      b: "the database is the hard part",
    },
    {
      ch: "Estimate",
      c: "Estimate requests per second, data size and latency",
      t: "numbers",
      b: "1 M requests a day ≈ 12 per second on average",
    },
    {
      ch: "Cache",
      c: "Caches trade freshness for speed",
      t: "cache",
      b: "and queues smooth out bursts of work",
      lo: true,
      q: Q(
        "Roughly how many requests per second is 1 million a day?",
        ["About 12", "About 1,000", "About 1"],
        "A day has 86,400 seconds; 1,000,000 / 86,400 ≈ 12.",
      ),
    },
  ]);
  F("A13.1", "Git history as part of your portfolio", [
    {
      ch: "History",
      c: "Reviewers read your history and pull requests",
      t: "evidence",
      b: "small commits show how you work",
    },
    {
      ch: "Conventions",
      c: "Conventional Commits make history readable",
      t: "format",
      b: "feat: add CSV export · fix: handle empty files",
    },
    {
      ch: "Releases",
      c: "Tags and releases show finished work",
      t: "release",
      b: "v1.0.0 with notes",
      lo: true,
      q: Q(
        "Which message follows Conventional Commits?",
        ["fix: handle empty input", "Fixed stuff", "update"],
        "type: description is the format tools understand.",
      ),
    },
  ]);
  F("A13.2", "A README that gets read", [
    {
      ch: "Pitch",
      c: "One sentence: what it does and for whom",
      t: "pitch",
      b: "reviewers spend under a minute",
    },
    { ch: "Use", c: "Install, real usage, tests", t: "proof", b: "copy-paste commands that work" },
    {
      ch: "Evidence",
      c: "Numbers and screenshots turn claims into evidence",
      t: "evidence",
      b: '"checks 500 sites in 4 s" + a screenshot',
      lo: true,
      q: Q(
        "What should the first line of a README do?",
        ["Say what the project does", "List the licence", "Thank contributors"],
        "Readers decide in seconds whether to keep reading.",
      ),
    },
  ]);
  F("A13.3", "Interview drill: designing tests", [
    {
      ch: "Classes",
      c: "Split inputs into classes and boundaries",
      t: "partitions",
      b: "valid · invalid · edges (0, 1, max, max+1)",
    },
    {
      ch: "Tools",
      c: "parametrize for tables, fixtures for setup, raises for errors",
      t: "pytest",
      b: "@pytest.mark.parametrize('age, ok', [...])",
    },
    {
      ch: "Doubles",
      c: "Fakes check outcomes; mocks check interactions",
      t: "doubles",
      b: "prefer outcomes when you can",
      lo: true,
      q: Q(
        "A field accepts 1–100. Which values are boundary tests?",
        ["0, 1, 100, 101", "50", "-5, 500"],
        "Bugs cluster at the edges of valid ranges.",
      ),
    },
  ]);
  F("A13.4", "Interview drill: flaky tests", [
    {
      ch: "Waits",
      c: "Wait for conditions, never for fixed times",
      t: "waits",
      b: "expect(x).to_be_visible() instead of sleep(2)",
    },
    {
      ch: "Causes",
      c: "Flakiness has a few usual causes",
      t: "causes",
      b: "timing · shared state · order dependence · real clocks and networks",
    },
    {
      ch: "Determinism",
      c: "Inject clocks and data",
      t: "fix",
      b: "tests control time and randomness",
      lo: true,
      q: Q(
        "A test passes alone but fails in the full suite. Likely cause?",
        ["Shared state between tests", "A slow machine", "The browser"],
        "Order dependence means another test left something behind.",
      ),
    },
  ]);
  F("A13.5", "QA leadership interviews", [
    {
      ch: "Judgement",
      c: "They test judgement and trade-offs",
      t: "focus",
      b: "what you chose not to test, and why",
    },
    {
      ch: "Strategy",
      c: "A one-page strategy",
      t: "page",
      b: "scope · risks · levels · pipeline · metrics · stop criteria",
    },
    {
      ch: "Stories",
      c: "Your stories: situation, action, result",
      t: "STAR",
      b: "with numbers where you have them",
      lo: true,
      q: Q(
        "A good QA metric is one that…",
        ["Drives a decision", "Is easy to count", "Goes up every sprint"],
        "Metrics that change nothing are noise.",
      ),
    },
  ]);
  F("A12.1", "A one-page spec", [
    { ch: "Problem", c: "Problem and users", t: "why", b: "who has the problem, and what they do today" },
    {
      ch: "Scope",
      c: "Must-haves and non-goals",
      t: "what",
      b: "non-goals protect scope as much as goals define it",
    },
    {
      ch: "Done",
      c: "Checkable done criteria",
      t: "done",
      b: "each one could become a test",
      lo: true,
      q: Q(
        "Why write non-goals?",
        ["They stop scope creep", "They are required by GitHub", "They fill the page"],
        "Saying what you won't build keeps the project finishable.",
      ),
    },
  ]);
  F("A12.2", "A walking skeleton", [
    {
      ch: "Thin slice",
      c: "The thinnest end-to-end version",
      t: "skeleton",
      b: "one request travels through every layer",
    },
    {
      ch: "Early",
      c: "Integration problems show up early, when cheap",
      t: "why",
      b: "deploy and CI work from day one",
    },
    {
      ch: "Set up",
      c: "CI, config and a deploy before features",
      t: "foundation",
      b: "every later feature rides on it",
      lo: true,
      q: Q(
        "What does a walking skeleton do?",
        ["Works end to end, with almost no features", "Has all features, untested", "Only the UI"],
        "It proves the whole pipeline before you invest in features.",
      ),
    },
  ]);
  F("A12.3", "Vertical slices", [
    {
      ch: "Slices",
      c: "One capability through every layer, merged and deployed",
      t: "slice",
      b: "UI + API + database for 'add a note'",
    },
    {
      ch: "Tests first",
      c: "Done criteria become tests before the code",
      t: "tests",
      b: "the slice is done when they pass",
    },
    {
      ch: "Small PRs",
      c: "Small pull requests with clear descriptions",
      t: "flow",
      b: "easy to review, easy to roll back",
      lo: true,
      q: Q(
        "Why slices instead of 'all the database first'?",
        ["Each slice is usable and testable on its own", "Databases are hard", "It is faster to type"],
        "Horizontal layers deliver nothing until the last one is done.",
      ),
    },
  ]);
  F("A12.4", "Polish and release", [
    {
      ch: "Docs",
      c: "Documentation and packaging make it usable by strangers",
      t: "docs",
      b: "README · install · examples",
    },
    { ch: "Version", c: "SemVer, tags and a changelog", t: "release", b: "1.4.2: breaking.feature.fix" },
    {
      ch: "Review",
      c: "Review it as an outsider would",
      t: "fresh eyes",
      b: "install from scratch and follow your own README",
      lo: true,
      q: Q(
        "You add a feature without breaking anything. 1.4.2 becomes…",
        ["1.5.0", "2.0.0", "1.4.3"],
        "New features bump the minor version and reset the patch.",
      ),
    },
  ]);
  F("A12.5", "A repeatable interview process", [
    { ch: "Clarify", c: "Clarify the problem and an example", t: "1", b: "inputs, outputs, edge cases" },
    { ch: "Brute force", c: "State a simple solution first", t: "2", b: "with its complexity" },
    {
      ch: "Optimise",
      c: "Improve it, then code it",
      t: "3",
      b: "a hash map or two pointers solve many problems",
    },
    {
      ch: "Test",
      c: "Test it out loud",
      t: "4",
      b: "walk through the example and an edge case",
      lo: true,
      q: Q(
        "Why say the brute-force solution?",
        ["It shows a working answer and a baseline", "Interviewers want slow code", "It's required"],
        "A correct baseline first, then improvement, beats silence.",
      ),
    },
  ]);
  /* ---------------- specialisations: security (S) and AI (I) */
  F("S1.1", "Plan the intrusion detector", [
    {
      ch: "Rules",
      c: "A few precise rules, each with a threshold and a time window",
      t: "rule",
      b: "5 failed SSH logins from one IP within 60 s → alert",
    },
    {
      ch: "Samples",
      c: "Collect sample logs, including lines that must not alert",
      t: "data",
      b: "a real attack, a forgetful user, normal traffic",
    },
    {
      ch: "Repo",
      c: "Set up the repository before the code",
      t: "setup",
      b: "README, tests folder, CI",
      lo: true,
      q: Q(
        "Why collect lines that must NOT alert?",
        ["To test for false positives", "To fill the file", "They are faster"],
        "A detector that cries wolf gets ignored.",
      ),
    },
  ]);
  F("S1.2", "Events, sliding windows and cooldowns", [
    {
      ch: "Parse",
      c: "Lines become typed events; rules see only events",
      t: "Event",
      b: "Event(time, ip, kind='ssh_fail')",
    },
    {
      ch: "Window",
      c: "A deque per IP keeps only the last 60 seconds",
      t: "sliding window",
      b: "drop old timestamps from the left, append the new one: O(1) per event",
    },
    { ch: "Threshold", c: "When the window holds 5 events, alert", t: "alert", b: "len(window) &gt;= 5" },
    {
      ch: "Cooldown",
      c: "A cooldown stops repeated alerts for the same attack",
      t: "cooldown",
      b: "no new alert for that IP for 10 minutes",
      lo: true,
      q: Q(
        "Why a deque rather than a list for the window?",
        ["popleft is O(1)", "Lists can't hold times", "Deques sort automatically"],
        "Removing from the front of a list shifts every item.",
      ),
    },
  ]);
  F("S1.3", "Following a live log file", [
    {
      ch: "Tail",
      c: "Start at the end and read new lines as they appear",
      t: "follow",
      b: "buffer a partial line until its newline arrives",
    },
    {
      ch: "Rotation",
      c: "Detect rotation by inode, truncation by size",
      t: "logrotate",
      b: "reopen the file and carry on",
    },
    {
      ch: "Alerts",
      c: "Send alerts to the console and a webhook",
      t: "outputs",
      b: "with retries that never block reading",
      lo: true,
      q: Q(
        "The log is rotated (renamed, new file created). What must the tailer do?",
        ["Notice the inode changed and reopen", "Keep reading the old file", "Crash"],
        "Otherwise it would watch a file nobody writes to any more.",
      ),
    },
  ]);
  F("S1.4", "Portfolio polish: detector", [
    { ch: "Scenarios", c: "End-to-end tests on sample logs", t: "tests", b: "including must-not-fire cases" },
    { ch: "CI", c: "Lint, types and tests on every push", t: "badge", b: "a green badge in the README" },
    {
      ch: "README",
      c: "Pitch, diagram, demo, limitations",
      t: "docs",
      b: "honest about what it doesn't detect",
      lo: true,
      q: Q(
        "Why list limitations?",
        ["It shows judgement and builds trust", "GitHub requires it", "To lower expectations"],
        "Reviewers trust a project that knows its edges.",
      ),
    },
  ]);
  F("S2.1", "Plan the file integrity monitor", [
    {
      ch: "Changes",
      c: "Detect content, permission, owner, new and deleted files",
      t: "what",
      b: "the five kinds of change",
    },
    {
      ch: "Paths",
      c: "Choose protected paths, each with a reason",
      t: "scope",
      b: "/etc/ssh, /usr/bin · exclude noisy logs and caches",
    },
    {
      ch: "Policy",
      c: "A validated TOML policy file",
      t: "config",
      b: "paths, exclusions, severities",
      lo: true,
      q: Q(
        "Why exclude log folders?",
        [
          "They change constantly and would drown real alerts",
          "They are secret",
          "Hashing logs is impossible",
        ],
        "Noise hides the changes that matter.",
      ),
    },
  ]);
  F("S2.2", "Baselines and comparison", [
    {
      ch: "Baseline",
      c: "Record path → hash and metadata",
      t: "baseline.json",
      b: "sorted JSON so diffs are readable",
    },
    {
      ch: "Hash",
      c: "Hash in chunks with SHA-256",
      t: "hashlib",
      b: "hashlib.file_digest(f, 'sha256'): big files use little memory",
    },
    {
      ch: "Compare",
      c: "Set operations find new and deleted paths",
      t: "diff",
      b: "new = now - before · gone = before - now · changed = same path, different hash",
      lo: true,
      q: Q(
        "Which set operation finds deleted files?",
        ["before - now", "now - before", "before & now"],
        "Paths in the baseline but not in the current scan were deleted.",
      ),
    },
  ]);
  F("S2.3", "Real-time watching", [
    {
      ch: "Events",
      c: "OS file notifications arrive as they happen",
      t: "watchdog",
      b: "created, modified, deleted, moved",
    },
    {
      ch: "Debounce",
      c: "Editors write in bursts: wait, then re-hash",
      t: "debounce",
      b: "only alert if the hash really changed",
    },
    {
      ch: "Report",
      c: "Reports grouped by severity",
      t: "report",
      b: "critical paths first",
      lo: true,
      q: Q(
        "Why re-hash before alerting?",
        ["A modified event doesn't prove the content changed", "To slow it down", "watchdog requires it"],
        "Touching a file without changing it still fires events.",
      ),
    },
  ]);
  F("S2.4", "Portfolio polish: integrity monitor", [
    {
      ch: "Tests",
      c: "Filesystem tests with tmp_path; secrets via monkeypatch",
      t: "tests",
      b: "no test touches your real files",
    },
    {
      ch: "Platforms",
      c: "Skip platform-specific tests explicitly; CI on several systems",
      t: "matrix",
      b: "Linux, macOS, Windows",
    },
    {
      ch: "Exit codes",
      c: "Meaningful exit codes for scripts",
      t: "contract",
      b: "0 clean · 1 changes found · 2 error",
      lo: true,
      q: Q(
        "Why distinct exit codes?",
        ["Scripts and CI can react to each outcome", "Style", "Python requires it"],
        "Automation reads exit codes, not prose.",
      ),
    },
  ]);
  F("S3.1", "Plan the secrets auditor", [
    {
      ch: "Patterns",
      c: "Patterns catch known credential formats",
      t: "regex",
      b: "AKIA… AWS keys, ghp_… GitHub tokens",
    },
    {
      ch: "Entropy",
      c: "Entropy catches random-looking unknown secrets",
      t: "entropy",
      b: "a 40-character random string scores high",
    },
    {
      ch: "Context",
      c: "Combine signals with context to avoid false alarms",
      t: "context",
      b: "variable names like password=, file types, test fixtures",
      lo: true,
      q: Q(
        "Why not alert on high entropy alone?",
        ["Hashes and IDs look random too", "Entropy is slow", "It misses keys"],
        "Context separates real secrets from harmless random strings.",
      ),
    },
  ]);
  F("S3.2", "Scan the tree and the history", [
    { ch: "Tree", c: "Scan tracked files", t: "working tree", b: "git ls-files" },
    {
      ch: "History",
      c: "Scan every past commit too",
      t: "history",
      b: "git log -p: a deleted secret is still in history",
    },
    {
      ch: "Added lines",
      c: "Only added lines matter; hunk headers give line numbers",
      t: "diffs",
      b: "lines starting with +",
    },
    {
      ch: "Baseline",
      c: "Fingerprint accepted findings so they don't re-alert",
      t: "allowlist",
      b: "hash of file + line content",
      lo: true,
      q: Q(
        "A secret was committed and then deleted. Is it safe?",
        ["No, it is still in the history", "Yes", "Only on main"],
        "Every old commit still contains it; rotate the secret.",
      ),
    },
  ]);
  F("S3.3", "Audit dependencies against OSV", [
    {
      ch: "Pins",
      c: "Read exact versions from the lock file, including transitive ones",
      t: "inputs",
      b: "requests==2.31.0, urllib3==1.26.5 …",
    },
    {
      ch: "Normalise",
      c: "Normalise names the way PyPI does",
      t: "names",
      b: "Typing_Extensions → typing-extensions",
    },
    {
      ch: "Query",
      c: "Ask OSV which versions are vulnerable",
      t: "OSV",
      b: "batch queries; report the fixed version",
      lo: true,
      q: Q(
        "Why include transitive dependencies?",
        ["Vulnerabilities hide in dependencies of dependencies", "They are bigger", "OSV needs them"],
        "You ship everything that gets installed, not only what you listed.",
      ),
    },
  ]);
  F("S3.4", "Ship it as a hook and a CI step", [
    {
      ch: "Hook",
      c: "A pre-commit hook stops secrets before they enter history",
      t: "pre-commit",
      b: "scan only staged files, and stay fast",
    },
    { ch: "CI", c: "CI is the safety net", t: "pipeline", b: "a full scan on every push" },
    {
      ch: "Exit codes",
      c: "Exit code bits combine findings",
      t: "bits",
      b: "1 secrets · 2 vulnerable deps · 3 both",
      lo: true,
      q: Q(
        "Why scan only staged files in the hook?",
        ["Speed: developers won't skip a fast hook", "Unstaged files can't hold secrets", "git requires it"],
        "Slow hooks get bypassed with --no-verify.",
      ),
    },
  ]);
  F("I1.1", "Plan the LLM evaluation", [
    {
      ch: "Criteria",
      c: "Define what 'good' means first",
      t: "criteria",
      b: "correct, grounded in sources, polite, under 120 words",
    },
    {
      ch: "Golden set",
      c: "Encode it in a versioned golden dataset",
      t: "dataset",
      b: "validated on load; coverage tracked by tag",
    },
    {
      ch: "Providers",
      c: "Hide model providers behind one interface",
      t: "adapter",
      b: "swap models without touching the evaluator",
      lo: true,
      q: Q(
        "Why version the golden dataset?",
        ["Scores are only comparable on the same data", "Git needs it", "It is smaller"],
        "Changing the test cases changes the score.",
      ),
    },
  ]);
  F("I1.2", "Scoring answers", [
    {
      ch: "Deterministic",
      c: "Cheap, repeatable checks first",
      t: "checks",
      b: "contains the citation? valid JSON? under the length limit?",
    },
    {
      ch: "Judge",
      c: "An LLM judge with an anchored rubric",
      t: "judge",
      b: "JSON schema output, validated; 1 = wrong … 5 = complete and sourced",
    },
    {
      ch: "Retry",
      c: "Extract, validate, retry once, then mark unscored",
      t: "robust",
      b: "never silently invent a score",
      lo: true,
      q: Q(
        "Why run deterministic checks before the judge?",
        ["They are free, fast and repeatable", "Judges can't read JSON", "Order doesn't matter"],
        "Save judge calls for what rules can't check.",
      ),
    },
  ]);
  F("I1.3", "Regression gates", [
    {
      ch: "Baseline",
      c: "Compare each run with a stored baseline",
      t: "diff",
      b: "list regressions case by case",
    },
    {
      ch: "Gate",
      c: "Aggregate tolerance plus strict must-pass cases",
      t: "gate",
      b: "average may drop 1 point; safety cases must always pass",
    },
    {
      ch: "Cache",
      c: "Cache responses by a content hash",
      t: "cost",
      b: "rerunning unchanged cases costs nothing",
      lo: true,
      q: Q(
        "Why have must-pass cases besides the average?",
        ["A small average drop can hide a critical failure", "To make CI slower", "Averages are wrong"],
        "One safety failure matters more than many small wins.",
      ),
    },
  ]);
  F("I1.4", "Evaluating retrieval and generation", [
    {
      ch: "Retrieval",
      c: "Did the right passages come back?",
      t: "recall@k",
      b: "is the source passage in the top 5?",
    },
    {
      ch: "Generation",
      c: "Did the answer use them well?",
      t: "checks + judge",
      b: "grounded, correct, complete",
    },
    {
      ch: "Baseline",
      c: "TF-IDF is a transparent baseline",
      t: "baseline",
      b: "its misses show where embeddings would help",
      lo: true,
      q: Q(
        "The answer is wrong but recall@5 is high. Where's the problem?",
        ["Generation", "Retrieval", "The dataset"],
        "The right passages were found, so the model misused them.",
      ),
    },
  ]);
  F("I2.1", "Collecting labelled data politely", [
    {
      ch: "Source",
      c: "Real labelled data from public issue trackers",
      t: "data",
      b: "issues with their labels and duplicates",
    },
    {
      ch: "Paginate",
      c: "Follow the Link header; respect rate limits",
      t: "API",
      b: "save raw JSON once, then work offline",
    },
    {
      ch: "Clean",
      c: "Deduplicate, strip templates, fix labels",
      t: "clean",
      b: "keep the raw files untouched",
      lo: true,
      q: Q(
        "Why save the raw JSON once?",
        ["Re-cleaning never needs the network again", "JSON is smaller", "Rate limits require it"],
        "You can change cleaning steps without re-downloading.",
      ),
    },
  ]);
  F("I2.2", "Duplicate detection is vector search", [
    {
      ch: "Vectors",
      c: "Turn each issue into a vector",
      t: "embed",
      b: "TF-IDF (fast, transparent) or embeddings (meaning across wording)",
    },
    {
      ch: "Similarity",
      c: "Rank by cosine similarity",
      t: "search",
      b: "the closest existing issues are likely duplicates",
    },
    {
      ch: "Evaluate",
      c: "Measure with known duplicate pairs",
      t: "metric",
      b: "is the true duplicate in the top 3?",
      lo: true,
      q: Q(
        "'App crashes on login' vs 'Sign-in makes it close'. Which finds them similar?",
        ["Embeddings", "TF-IDF", "Neither"],
        "Embeddings capture meaning even with different words.",
      ),
    },
  ]);
  F("I2.3", "Classify with structured output", [
    {
      ch: "Schema",
      c: "A Pydantic schema with Literal choices",
      t: "schema",
      b: "label: Literal['bug', 'feature', 'question']",
    },
    {
      ch: "Prompt",
      c: "Label definitions and a few examples in the prompt",
      t: "few-shot",
      b: "one example per label",
    },
    {
      ch: "Validate",
      c: "Validate every response; retry once",
      t: "robust",
      b: "then fall back to 'needs triage'",
      lo: true,
      q: Q(
        "What does Literal[...] add?",
        ["Any other label fails validation", "Speed", "Nothing at run time"],
        "The model can't invent a label your code doesn't handle.",
      ),
    },
  ]);
  F("I2.4", "Ship the triage service", [
    { ch: "API", c: "FastAPI with typed request and response models", t: "service", b: "/docs is generated" },
    {
      ch: "Inject",
      c: "Inject the model and index; fake them in tests",
      t: "tests",
      b: "tests run offline in seconds",
    },
    {
      ch: "Docker",
      c: "One command to run it anywhere",
      t: "image",
      b: "docker run -p 8000:8000 triage",
      lo: true,
      q: Q(
        "Why inject the model?",
        ["Tests can use a fake without network or cost", "It is faster in production", "FastAPI requires it"],
        "Dependency injection keeps tests cheap and deterministic.",
      ),
    },
  ]);
  F("I3.1", "An agent is a model in a loop with tools", [
    {
      ch: "Tools",
      c: "Define tools with strict schemas and short results",
      t: "tools",
      b: "run_tests() · read_file(path) · write_file(path, text)",
    },
    {
      ch: "Loop",
      c: "The model asks for tools until the job is done",
      t: "loop",
      b: "model → tool call → result → model …",
    },
    {
      ch: "Stop",
      c: "Stop on target, step limit, budget, or no progress",
      t: "guards",
      b: "never let it loop forever",
      lo: true,
      q: Q(
        "Why a step limit?",
        ["A confused agent could loop forever and spend money", "Tools are slow", "Models need it"],
        "Guards keep cost and time bounded.",
      ),
    },
  ]);
  F("I3.2", "Building the loop", [
    { ch: "Send", c: "Send the conversation and the tool list", t: "1", b: "messages + tool schemas" },
    { ch: "Execute", c: "Run each requested tool", t: "2", b: "return each result with its tool call id" },
    {
      ch: "Repeat",
      c: "Repeat until the model answers without a tool call",
      t: "3",
      b: "or a guard stops it",
    },
    {
      ch: "Errors",
      c: "Tool errors become results the model can react to",
      t: "errors",
      b: '"FileNotFoundError: tests/x.py"',
      lo: true,
      q: Q(
        "A tool raises. What should the loop do?",
        ["Return the error as the tool result", "Crash", "Silently skip it"],
        "The model can often recover if it sees what went wrong.",
      ),
    },
  ]);
  F("I3.3", "Guarding the quality of generated tests", [
    {
      ch: "Static",
      c: "Static guards with ast",
      t: "ast",
      b: "every test asserts something meaningful; no forbidden calls",
    },
    {
      ch: "Dynamic",
      c: "Run repeatedly and in random order",
      t: "flakiness",
      b: "a test that sometimes fails is rejected",
    },
    {
      ch: "Mutation",
      c: "Mutation testing checks the tests catch bugs",
      t: "mutants",
      b: "flip a > to >=: a good suite fails",
      lo: true,
      q: Q(
        "What does a surviving mutant mean?",
        ["The tests didn't notice a real change", "The code is perfect", "The mutation was invalid"],
        "If changing the code doesn't break a test, the tests are too weak there.",
      ),
    },
  ]);
  F("I3.4", "Benchmarking the agent honestly", [
    {
      ch: "Modules",
      c: "Varied real modules, several runs each",
      t: "benchmark",
      b: "medians and ranges, not one lucky run",
    },
    {
      ch: "Metrics",
      c: "Coverage, mutation score, steps and cost",
      t: "report",
      b: "compared with a one-shot baseline",
    },
    {
      ch: "Limits",
      c: "Say where it fails",
      t: "honesty",
      b: "and show one failure in detail",
      lo: true,
      q: Q(
        "Why several runs per module?",
        ["Model output varies run to run", "To use the budget", "CI requires it"],
        "Medians and ranges show the real behaviour, not a lucky sample.",
      ),
    },
  ]);
})();
