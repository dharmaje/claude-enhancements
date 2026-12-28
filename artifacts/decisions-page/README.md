# Decisions page

A private page where Claude puts every question it needs you to answer.  You answer with a key press, type `scan <topic>` in the chat, and Claude acts on your answers.

## Requirements

- A Claude app that can publish artifact pages, with the artifact database available on your account.
- A session with tools to publish a page and to read and write its database rows.
- Python 3, only for the optional self-test.

[handoff.md](handoff.md), section 2, lists each requirement and how to check it.

## Files

| File | What it is |
| --- | --- |
| [handoff.md](handoff.md) | Instructions for Claude: setup, row format, the scan skill, checks and keys |
| [decisions-template.html](decisions-template.html) | The page template, v4.0.  43,432 bytes, SHA-256 `383623230db205ecf63d02c77e535f3ac78fdcd2e0e07d21d19a5ad27452f1c6`. |
| [test/](test/) | A self-test that runs the page in your browser with a stand-in database |

## Quick start

1. Attach `handoff.md` and `decisions-template.html` to a Claude session.
2. Paste the prompt from section 3 of the handoff, with your topic.
3. Open the page link Claude gives you and answer the sample row.
4. Type `scan <topic>` in the chat.

## Try it without an account

```sh
python3 test/make_test_page.py decisions-template.html decisions-self-test.html
```

Open `decisions-self-test.html` in a browser.  The page presses the keys itself and lists 20 checks as PASS or FAIL.

## Privacy

The page makes no outside requests and uses system fonts.  Rows are stored in the artifact's database on claude.ai, readable by anyone you share the page with.
