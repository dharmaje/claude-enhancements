#!/usr/bin/env python3
"""Build a demo of the decisions page with made-up rows, for trying it or taking screenshots.

Run with no arguments to see this help.

Example:
  python3 make_demo_page.py ../decisions-template.html /tmp/decisions-demo.html

Open the output file in a browser.  The rows are made up and live in memory, so nothing is saved.
Add one of these to the address to open the page in a given state:
  #list      the full list
  #evidence  the Evidence pop-up
  #goto      the Go to pop-up with its list of decisions

Standard library only.
"""
import sys

DEMO = r'''<script>
(function () {
  const rows = {
    D1: { order: 1, kind: "choice", question: "Which day should the quarterly report go out?", context: "The report is ready.  Two readers are away on Friday, and the mailing list closes tonight.", recommendation: "Thursday, because everyone is in.", options: ["Thursday", "Friday", "Next week"], whyNow: "The mailing list closes tonight.", due: "Wed, 5 PM", refs: [{ id: "D3", note: "the budget row the report cites" }], evidence: [{ text: "On Thursday: the report is scheduled for 9 AM that day.  On the others: the same, on that day." }, { text: "Source: the team calendar, checked today.  Two readers are marked away on Friday." }, { text: "Not checked: whether the readers who are away want it held for them." }] },
    D2: { order: 2, kind: "yesno", question: "Renew the project's domain name for another year?", context: "It expires in 12 days.  The site still gets visits every week.", recommendation: "Yes.  Letting it lapse would break every published link.", due: "Jan 9", evidence: [{ text: "On Yes: the renewal is prepared for your confirmation.  Nothing is paid without it." }, { text: "On No: nothing is done, and the domain lapses on its expiry date." }] },
    D3: { order: 3, kind: "choice", question: "How should the travel budget overrun be handled?", context: "Travel is 8 percent over plan for the quarter.  Training is under plan by a similar amount.", recommendation: "Move from training.  It covers the overrun with no new request.", options: ["Move from training", "Ask for more", "Cut one trip"], group: "Budget", evidence: [{ text: "On Move from training: the two lines are adjusted in the draft budget for your review." }] },
    D4: { order: 4, kind: "choice", question: "What should happen to the vendor's follow-up email?", context: "They ask for a call.  Nothing is owed to them.", recommendation: "Archive.  No reply is needed.", options: ["Archive", "Reply", "Keep in Inbox"], email: { type: "promotional", narrative: "A sales follow-up offering a demo." }, evidence: [{ text: "On Archive: the email moves to Archive and nothing is sent." }] },
    D5: { order: 5, kind: "action", question: "Sign the updated contractor agreement.", context: "The signing link was sent to you on Monday.  Work can start once it is signed.", recommendation: "", evidence: [{ text: "On Done: the contractor is told that work can start." }, { text: "On Not yet: this row stays open." }] },
    D6: { order: 6, kind: "yesno", question: "Publish the release notes as drafted?", context: "The draft covers four changes.  One reviewer has approved it.", recommendation: "Yes.  The draft matches the list of merged changes.", group: "Release", evidence: [{ text: "On Yes: the notes are prepared for posting and shown to you once more before anything is posted." }] }
  };
  for (const id in rows) { rows[id].answer = rows[id].answer || ""; rows[id].notes = ""; }
  let cb = null;
  const fire = () => { if (cb) cb({ docs: Object.keys(rows).sort((a, b) => rows[a].order - rows[b].order).map(id => ({ id, data: () => Object.assign({}, rows[id]) })) }); };
  const db = { collection: () => ({ orderBy: () => ({ onSnapshot: (f) => { cb = f; setTimeout(fire, 10); } }), doc: (id) => ({ update: async (p) => { Object.assign(rows[id], p); setTimeout(fire, 5); } }) }) };
  window.claude = { use: async (n) => n === "db" ? db : { can: async () => true } };
  const key = (k) => document.body.dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true }));
  setTimeout(() => {
    const state = location.hash.slice(1);
    if (state === "list") { key("v"); setTimeout(() => key("j"), 50); }
    if (state === "evidence") key("e");
    if (state === "goto") { key("g"); const i = document.getElementById("goin"); i.dispatchEvent(new KeyboardEvent("keydown", { key: "?", bubbles: true, cancelable: true })); i.value = "3"; i.dispatchEvent(new Event("input", { bubbles: true })); }
  }, 300);
})();
</script>
'''

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 0
    page = open(sys.argv[1], encoding="utf-8", newline="").read()
    for key, val in [("__PAGE_NAME__", "Website launch"), ("__CHANNEL_NAME__", ""), ("__CHANNEL_ID__", "demo"), ("__TOPIC__", "Website launch")]:
        if page.count(key) != 1:
            sys.exit("Placeholder %s was not found exactly once.  Nothing was written." % key)
        page = page.replace(key, val)
    a = page.index("<script>\nconst CONFIG")
    with open(sys.argv[2], "w", encoding="utf-8", newline="") as f:
        f.write(page[:a] + DEMO + page[a:])
    print("Wrote", sys.argv[2], "- open it in a browser.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
