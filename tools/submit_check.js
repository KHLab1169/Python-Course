// Browser check of "Submit answer" (Python course): code that never finishes must say it was stopped,
// the busy label must move on from "Loading Python" once Python is ready, and the model answer must pass.
// Runs on a copy of the course in a temporary folder, so it never touches your own my-progress.json.
//   usage: node tools/submit_check.js PORT [EXERCISE]      (from the repository folder; default 1.1a)
const { chromium } = require("playwright");
const { spawn, spawnSync } = require("child_process");
const { refuseBusyPort } = require("./port_guard");
const fs = require("fs");
const os = require("os");
const path = require("path");

const port = Number(process.argv[2]);
const eid = process.argv[3] || "1.1a";
const lid = eid.replace(/[a-z]+$/, "");
const problems = [];
function check(ok, what) {
  console.log((ok ? "ok    " : "FAIL  ") + what);
  if (!ok) problems.push(what);
}

(async () => {
  await refuseBusyPort(port);
  // The files git tracks, as they are in the working folder (so uncommitted changes are checked too).
  const work = fs.mkdtempSync(path.join(os.tmpdir(), "submit-check-"));
  const copied = spawnSync("sh", ["-c", 'git ls-files -z | xargs -0 cp --parents -t "$0"', work], {
    stdio: "inherit",
  });
  if (copied.status !== 0) throw new Error("couldn't copy the course to " + work);
  const server = spawn("python3", ["start.py", "--no-browser"], { cwd: work, stdio: "ignore" });
  const browser = await chromium.launch();
  try {
    await new Promise((r) => setTimeout(r, 2500));
    const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    await page.goto(`http://127.0.0.1:${port}/#curriculum`);
    await page.waitForTimeout(2500);
    await page.evaluate((lid) => {
      const d = document.querySelector('details.item[data-item="' + lid + '"]');
      for (let x = d; x; x = x.parentElement) if (x.tagName === "DETAILS") x.open = true;
    }, lid);
    await page.waitForTimeout(800);
    const item = `details.item[data-item="${lid}"]`;
    const submit = async (code) => {
      await page.evaluate(
        ([eid, code]) => {
          document.getElementById("ed-" + eid).value = code;
        },
        [eid, code],
      );
      await page.click(`[data-act="check"][data-id="${eid}"]`);
    };
    // Wait for text in the lesson, noting every busy label shown on the way.
    const waitFor = async (pattern, seconds, labels) => {
      for (let i = 0; i < seconds * 4; i++) {
        const text = await page.$eval(item, (d) => d.innerText);
        const label = await page.$eval(item, (d) => (d.querySelector(".ed-act .note") || {}).innerText || "");
        if (label && labels && labels.indexOf(label) < 0) labels.push(label);
        if (pattern.test(text)) return true;
        await page.waitForTimeout(250);
      }
      return false;
    };

    const labels = [];
    await submit("while True:\n    pass\n");
    const stopped = await waitFor(/Stopped after 20 seconds/, 120, labels);
    check(stopped, "code that never finishes: the panel says it was stopped");
    check(
      labels.indexOf("Checking...") >= 0,
      `the busy label moves on to "Checking..." (labels shown: ${labels.join(" | ")})`,
    );

    const solution = await page.evaluate(
      ([lid, eid]) =>
        JSON.parse(document.getElementById("pycc-content").textContent).lessons[lid].exercises[eid].solution,
      [lid, eid],
    );
    const restarted = [];
    await submit(solution);
    check(await waitFor(/tests? passed/i, 120, restarted), "the model answer passes after Python restarted");
    check(
      !restarted.some((l) => /first time only/.test(l)),
      `after a time-out the label doesn't claim a first-time download (labels shown: ${restarted.join(" | ")})`,
    );
    check(
      !(await page.$eval(item, (d) => /Stopped after 20 seconds/.test(d.innerText))),
      "the old message is gone",
    );
    check(errors.length === 0, `no page errors (${errors.slice(0, 2)})`);
  } finally {
    await browser.close();
    spawnSync("python3", ["start.py", "--stop"], { cwd: work, stdio: "ignore" });
    server.kill();
    fs.rmSync(work, { recursive: true, force: true });
  }
  console.log(problems.length ? `\n${problems.length} PROBLEMS` : "\nALL GOOD");
  process.exit(problems.length ? 1 : 0);
})();
