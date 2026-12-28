#!/usr/bin/env python3
"""Build a self-test page for the decisions page template.

Run with no arguments to see this help.

Example:
  python3 make_test_page.py ../decisions-template.html /tmp/decisions-self-test.html

Then open the output file in a browser.  The page runs against a stand-in database kept in memory,
presses the keys itself and shows a PASS or FAIL line per check in a panel at the bottom.  The tab title
becomes "PASS n/n" or "FAIL n/n".  Nothing is published and nothing leaves the browser.

Standard library only.
"""
import sys

MOCK = r'''<script>
(function () {
  const rows = {};
  for (let i = 1; i <= 12; i++) rows["D" + i] = { order: i, kind: "choice", question: "Test question " + i, context: "Test context.", recommendation: "A, for the test.", options: ["A", "B", "C"], evidence: [{ text: "On A: nothing is carried out." }], answer: "", notes: "" };
  let cb = null;
  const fire = () => { if (cb) cb({ docs: Object.keys(rows).sort((a, b) => rows[a].order - rows[b].order).map(id => ({ id, data: () => Object.assign({}, rows[id]) })) }); };
  const db = { collection: () => ({ orderBy: () => ({ onSnapshot: (f) => { cb = f; setTimeout(fire, 10); } }), doc: (id) => ({ update: async (p) => { Object.assign(rows[id], p); setTimeout(fire, 5); } }) }) };
  window.claude = { use: async (n) => n === "db" ? db : { can: async () => true } };
  window.__rows = rows; window.__fire = fire;
})();
</script>
'''

TEST = r'''<script>
(async function () {
  const results = [], wait = (ms) => new Promise(r => setTimeout(r, ms));
  const check = (name, ok, got) => results.push({ name, ok: !!ok, got: ok ? "" : String(got) });
  const key = (k) => document.body.dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true }));
  const cur = () => { const c = document.querySelector(".fcard"); return c ? c.id.slice(2) : null; };
  const $ = (id) => document.getElementById(id);
  const inKey = (k) => $("goin").dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true, cancelable: true }));
  const type = (v) => { $("goin").value = v; $("goin").dispatchEvent(new Event("input", { bubbles: true })); };
  try {
    await wait(300);
    check("Focus view opens on the first decision", cur() === "D1" && /12 items wait/.test($("count").textContent), cur() + " / " + $("count").textContent);
    key("e"); const ev = $("evm"); const opened = ev.open;
    ev.dispatchEvent(new KeyboardEvent("keydown", { key: " ", bubbles: true })); ev.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
    check("e opens Evidence and Space closes it", opened && !ev.open, opened + " / " + ev.open);
    key("e"); ev.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
    check("Esc closes Evidence", !ev.open, ev.open);
    key("1"); await wait(80);
    check("1 answers with the first option and opens the next decision", window.__rows.D1.answer === "A" && cur() === "D2", window.__rows.D1.answer + " / " + cur());
    key("p"); await wait(40); key("1"); await wait(80);
    check("p goes back, and pressing the chosen answer again clears it", window.__rows.D1.answer === "" && cur() === "D1", JSON.stringify(window.__rows.D1.answer) + " / " + cur());
    key("m"); const det = document.querySelector("details.next"), firstNum = det && det.querySelector(".num");
    check("m opens the waiting list, numbered for Go to", det && det.open && firstNum && firstNum.textContent === "2", det && det.open);
    key("g"); const gom = $("gom");
    check("g opens Go to with the cursor in the field", gom.open && document.activeElement === $("goin"), gom.open);
    type("10"); inKey("Enter"); await wait(40);
    check("10 and Enter open the tenth decision", !gom.open && cur() === "D10", cur());
    key("g"); type("99"); inKey("Enter"); await wait(20); const stayed = gom.open;
    inKey("?"); const listed = !$("golist").hidden && document.querySelectorAll(".gorow").length === 12;
    inKey("Escape"); await wait(20);
    check("An unknown number keeps Go to open", stayed, stayed);
    check("? lists every decision with its number", listed, document.querySelectorAll(".gorow").length);
    check("Esc cancels Go to and stays put", !gom.open && cur() === "D10", gom.open + " / " + cur());
    key("v"); await wait(40);
    check("v opens the full list of compact rows", document.querySelectorAll(".lrow").length === 11 && cur() === "D10", document.querySelectorAll(".lrow").length + " / " + cur());
    const seen = [];
    for (const k of ["k", "j", "h", "l", "ArrowUp", "ArrowDown"]) { key(k); await wait(25); seen.push(cur()); }
    check("j k h l and the arrow keys move through the list", seen.join(",") === "D9,D10,D9,D10,D9,D10", seen.join(","));
    key("1"); await wait(80);
    const hid = document.querySelectorAll(".lrow").length === 10 && cur() === "D11";
    key("f"); await wait(30); const shown = document.querySelectorAll(".lrow").length === 11;
    key("f"); await wait(30); const hidden = document.querySelectorAll(".lrow").length === 10;
    check("An answered row leaves the full list and the next one opens", hid, cur());
    check("f shows and hides answered rows", shown && hidden, shown + " / " + hidden);
    key("j"); await wait(60);
    const fb = document.querySelector("footer").getBoundingClientRect().bottom;
    check("On the last row the footer is in view", cur() === "D12" && fb <= window.innerHeight + 1, cur() + " / " + Math.round(fb) + " > " + window.innerHeight);
    key("g"); type("1"); inKey("Enter"); await wait(60);
    check("Going to the first row scrolls back to the top", cur() === "D1" && window.scrollY === 0, cur() + " / " + window.scrollY);
    key("v"); await wait(40);
    check("v returns to Focus view", document.querySelectorAll(".lrow").length === 0 && $("filterbtn").hidden, document.querySelectorAll(".lrow").length);
    const total = () => parseInt($("count").textContent, 10) + (parseInt(($("count").textContent.match(/(\d+) answered/) || [])[1], 10) || 0);
    const add = (n) => { window.__rows["D" + n] = { order: n, kind: "yesno", question: "Added " + n, context: "", recommendation: "", answer: "", notes: "" }; window.__fire(); };
    const before = total(); document.querySelector(".fcard textarea").focus(); add(13); await wait(20);
    const kept = total() === before; document.activeElement.blur(); await wait(120);
    check("A row added while in Notes shows after leaving Notes", kept && total() === before + 1, kept + " / " + $("count").textContent);
    document.querySelector(".fcard textarea").focus(); add(14); await wait(20);
    const btn = document.querySelector(".fcard .opt"), fid = cur();
    btn.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); document.activeElement.blur(); await wait(150);
    const still = btn.isConnected; btn.dispatchEvent(new PointerEvent("pointerup", { bubbles: true })); btn.click(); await wait(120);
    check("A slow click from Notes onto an answer still counts", still && window.__rows[fid].answer === "A" && total() === before + 2, still + " / " + window.__rows[fid].answer + " / " + $("count").textContent);
    check("The footer names no app", /paste it in the chat\.$/.test($("foot").textContent), $("foot").textContent);
    const res = performance.getEntriesByType("resource");
    check("The page made no outside requests", res.length === 0, res.map(r => r.name).join(", "));
  } catch (err) { check("The test ran to the end", false, err && err.stack); }
  const bad = results.filter(r => !r.ok).length;
  document.title = (bad ? "FAIL " : "PASS ") + (results.length - bad) + "/" + results.length;
  const panel = document.createElement("pre");
  panel.id = "selftest";
  panel.style.cssText = "margin:16px;padding:12px;border:2px solid " + (bad ? "#b00020" : "#1b7f3b") + ";border-radius:8px;font:13px/1.5 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap";
  panel.textContent = document.title + "\n" + results.map(r => (r.ok ? "PASS  " : "FAIL  ") + r.name + (r.ok ? "" : "  (got: " + r.got + ")")).join("\n");
  document.body.appendChild(panel);
})();
</script>
'''

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 0
    page = open(sys.argv[1], encoding="utf-8", newline="").read()
    for key, val in [("__PAGE_NAME__", "Self-test"), ("__CHANNEL_NAME__", ""), ("__CHANNEL_ID__", "self-test"), ("__TOPIC__", "Self-test")]:
        if page.count(key) != 1:
            sys.exit("Placeholder %s was not found exactly once.  Nothing was written." % key)
        page = page.replace(key, val)
    a = page.index("<script>\nconst CONFIG"); b = page.rindex("</body>")
    with open(sys.argv[2], "w", encoding="utf-8", newline="") as f:
        f.write(page[:a] + MOCK + page[a:b] + TEST + page[b:])
    print("Wrote", sys.argv[2], "- open it in a browser.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
