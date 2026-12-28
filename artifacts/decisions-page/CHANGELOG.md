# Changelog: decisions page

Most recent first.  Versions are `major.minor.patch`: a fix raises patch, a new feature minor and a redesign major.

**To upgrade a page:** give Claude the current `decisions-template.html` and `handoff.md`, and ask it to upgrade your page.  Your rows, answers and notes stay in place.

## v4.0.1 (December 28, 2026)

- **Fixed:** rows Claude adds or changes while your cursor is in Notes now show as soon as you leave the field.  Before, they could stay hidden until the next save or a reload.
- **Self-test:** two new checks, 22 in all.

## v4.0 (December 28, 2026)

First public version.

- **Changed:** lighter dark blue background in dark mode.
- Major version for the changes since v3.4.

## Before the public release

| Version | What changed |
| --- | --- |
| v3.11 | Header comment describes the page as it is.  No change in behavior. |
| v3.10 | System fonts and no outside requests.  Generic wording. |
| v3.9 | Go to numbers in the waiting list.  The page can name no app. |
| v3.8 | The full list scrolls by itself to the row in focus |
| v3.7 | Go to (`g`) |
| v3.6 | Compact full list with answered rows hidden.  `j` `k` `h` `l` and arrow keys. |
| v3.5 | Evidence in a pop-up.  A key for every button. |
| v3.4 | Number keys answer.  `n`, `p`, `s`, `/`.  An answer opens the next decision.  Optional topic. |
| v3 to v3.3 | Focus view, recommendation marked, two-column card, answer bar across the bottom |
