# Pages

`page.html` makes two kinds of page: decision cards and the queue. It needs no install and loads nothing from the internet.

## How to make a page

Use a plain file copy and your normal file edit. Do not write a script for this, and do not leave a helper file behind.

1. Copy `quoin/pages/page.html` to `output/`, with a name such as `cards-weekly-report.html` or `queue.html`. Never change the original.
2. In the copy, replace only the data between `<script type="application/json" id="data">` and the next `</script>`. Keep it valid JSON. Write every `<` inside a text as `<`.
3. Set `built` to the real date and time from the computer. Take `look` from "Your look" in `quoin/VISUALS.md`: `name` is the company, `main` is a color such as `#1f4e57`. Leave a value empty if it is not set.
4. Read the data block back and check the commas, quotes and codes. If the page finds a mistake, it says so when it opens. Then tell me its path.

Never put a Secret on a page. Do not put Client data on a page that someone else will see. Both are explained in `quoin/DATA.md`.

## Decision cards: `cards: [topic]`

Use it when three or more decisions wait on me. The example in `page.html` shows the shape.

- One question on each card, with its own `code`. Two to four options. Use `"multi": true` when I may pick more than one.
- Mark your recommendation with `"pick": true`, and say why in `why`, in one or two sentences. If you have no basis for one, mark none and say so.
- Put the file that supports the card in `source`.
- A send, a publish, a delete or a payment never goes on a card. Ask me for those one at a time.

## My answers: `answers: [paste, or a file]`

I paste the copied text, or name the saved file. It is often in my downloads folder.

1. Check that the page name and the codes match the page you made. If not, stop and say so.
2. Show what you read: each code, my pick and my note. A note wins over the pick when they disagree; ask if it is not clear.
3. Add each real decision to `quoin/DECISIONS.md`. Write "accepted the recommendation" where I did.
4. Leave a card with no answer open, in `quoin/HANDOFF.md`. Never fill it in for me.
5. An answer is not my yes to send, publish, delete or spend.

## The queue: `queue`

One page with everything that is open. It is a copy of the files at one moment; the files win.

Read the newest entry in `quoin/HANDOFF.md`, and each `quoin/ROADMAP*.md`. Use only what they say. Skip a file that is still a template. If there is nothing open, say so and make no page. The data has this shape:

```json
{"kind": "queue", "page": "queue", "title": "What needs me", "lead": "From HANDOFF.md and ROADMAP.md", "built": "2027-01-15 09:00", "look": {"name": "", "main": ""},
 "items": [{"code": "Q1", "title": "Approve the report template", "project": "Weekly report", "state": "yes", "due": "2027-01-16", "waits": "", "source": "HANDOFF.md"}],
 "projects": [{"name": "Weekly report", "done": 2, "total": 5, "next": "Draft the template"}]}
```

- `state` is one of: `yes` (waits on my yes), `me` (mine to do), `agent` (you can start), `waiting` (on someone else, named in `waits`), `done` (finished since the last handoff).
- `due` is a date, or empty. Never invent a date. The page works out what is late and what comes first.
- `done` and `total` are counted from the roadmap. Never guess them.
- Each item appears once. Name the file it came from in `source`.
