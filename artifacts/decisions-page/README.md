# Decisions page

A private page where Claude puts every question it needs you to answer.  You answer with a key press, type `scan <topic>` in the chat, and Claude acts on your answers.

## What it looks like

The rows in these screenshots are made up.

**Focus view.**  One decision at a time, with the recommended answer first.  Every button shows its key.

![Focus view showing one decision with three numbered answer buttons](images/focus-view.png)

**Full list.**  Each decision is one row, and the row you are on opens as the full card.

![Full list with compact rows and one row opened as a full card](images/full-list.png)

**Go to.**  Press `g`, type a number and press Enter.  `?` lists the decisions.

![Go to pop-up with a number field and a numbered list of decisions](images/go-to.png)

**Evidence.**  What each answer carries out, then the sources.  Space or Esc closes it.

![Evidence pop-up listing what each answer carries out](images/evidence.png)

## Requirements

- A Claude app that can publish artifact pages, with the artifact database available on your account.
- A session with tools to publish a page and to read and write its database rows.
- Python 3, only for the optional self-test.

[handoff.md](handoff.md), section 2, lists each requirement and how to check it.

## Files

| File | What it is |
| --- | --- |
| [handoff.md](handoff.md) | Instructions for Claude: setup, row format, the scan skill, checks and keys |
| [decisions-template.html](decisions-template.html) | The page template, v4.0.1.  44,107 bytes, SHA-256 `b1e05d6b1d2b3e284c159434fd42a9520ff72324aab8bf6118d68ee2a6feeeb1`. |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version, and how to upgrade a page |
| [test/](test/) | A self-test and a demo page that run in your browser with a stand-in database |
| [images/](images/) | The screenshots above |

## Quick start

1. Attach `handoff.md` and `decisions-template.html` to a Claude session.
2. Paste the prompt from section 3 of the handoff, with your topic.
3. Open the page link Claude gives you and answer the sample row.
4. Type `scan <topic>` in the chat.

## Try it without an account

```sh
python3 test/make_test_page.py decisions-template.html decisions-self-test.html
```

Open `decisions-self-test.html` in a browser.  The page presses the keys itself and lists 22 checks as PASS or FAIL.

To try the page by hand with made-up rows:

```sh
python3 test/make_demo_page.py decisions-template.html decisions-demo.html
```

## Privacy

The page makes no outside requests and uses system fonts.  Rows are stored in the artifact's database on claude.ai, readable by anyone you share the page with.
