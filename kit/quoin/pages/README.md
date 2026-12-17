# Pages

`page.html` makes three kinds of page: decision cards, the queue and the status page. `show.html` makes a one-page view for a reader. They need no install and load nothing from the internet.

## How to make a page

Use a plain file copy and your normal file edit. Do not write a script for this, and do not leave a helper file behind.

1. Copy `quoin/pages/page.html` (or `show.html`, for a view) to `output/`, with a name such as `cards-weekly-report.html` or `queue.html`. Never change the original.
2. In the copy, replace only the data between `<script type="application/json" id="data">` and the next `</script>`. Keep it valid JSON. Inside a text, write every "less than" sign as the six characters `\u003c`. Without this, text from a file could run as code.
3. Set `built` to the real date and time from the computer. Take `look` from "Your look" in `quoin/VISUALS.md`: `name` is the company, `main` is a color such as `#1f4e57`. For a view, `font` too. Leave a value empty if it is not set.
4. Read the data block back and check the commas, quotes and codes. The page finds many mistakes, and says so when it opens. It cannot find a wrong fact. Then tell me its path.

Never put a Secret on a page. Do not put Client data on a page that someone else will see. Both are explained in `quoin/DATA.md`.

## Decision cards: `cards: [topic]`

Use it when three or more decisions wait on me. The example in `page.html` shows the shape.

- One question on each card, with its own `code`. Two to four options. Use `"multi": true` when I may pick more than one.
- Each option has its own `key`, a letter such as `"a"`.
- Mark your recommendation with `"pick": true`, and say why in `why`, in one or two sentences. If you have no basis for one, mark none and say so.
- Put the file that supports the card in `source`.
- A send, a publish, a delete or a payment never goes on a card. Ask me for those one at a time.

## My answers: `answers: [paste, or a file]`

I paste the copied text, or name the saved file. It is often in my downloads folder.

1. Check that the page name and the codes match the page you made. If not, stop and say so.
2. Show what you read: each code, my pick and my note. "Own answer" means the note is my answer. A note wins over the pick when they disagree; ask if it is not clear.
3. If the page name starts with `inbox-` or `clean-`, do step 5 of `quoin/prompts/inbox.md` or `quoin/prompts/clean.md` in place of this step. Otherwise, add each real decision to `quoin/DECISIONS.md`. Write "accepted the recommendation" where I did.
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

## The status page: `status`

`quoin/prompts/status.md` says what to check. The data has this shape:

```json
{"kind": "status", "page": "status", "title": "Quoin status", "lead": "Read from the files. Nothing was changed.", "built": "2027-01-15 09:00", "look": {"name": "", "main": ""},
 "health": [{"code": "H1", "name": "Last wrap", "state": "look", "detail": "2027-01-04, 11 days ago", "source": "HANDOFF.md", "do": "wrap"}],
 "inventory": [{"name": "Recipes", "items": ["weekly client report"]}],
 "old": [{"code": "O1", "name": "ROADMAP.md is still a template", "source": "ROADMAP.md"}]}
```

- `state` is `good`, `look` or `unknown`. `do` is the word to type, or empty.

## A one-page view: `show: [topic]`

Copy `show.html`. Replace the whole data block. Keep `title`, `lead`, `number`, `facts` (three at most) and `decision`; leave one out if there is none. For one big number and no picture, leave out `shape`. `size` is `page`, `screen`, `phone` or `ultra`. `shape` is one of these six:

```json
{"type": "flow", "steps": [{"label": "Ask", "detail": "One form", "state": "done"}, {"label": "Draft", "detail": "Same day"}]}
{"type": "timeline", "points": [{"date": "2027-01-15", "label": "Test starts", "detail": "", "state": "due"}, {"date": "2027-02-01", "label": "Decide"}]}
{"type": "compare", "columns": ["", "Weekly", "Monthly"], "rows": [["Cost", "$400", "$250"]], "pick": "Weekly"}
{"type": "bars", "unit": "Hours each week", "bars": [{"label": "Invoices", "value": 12}, {"label": "Reports", "value": 5}]}
{"type": "roles", "lanes": [{"who": "Owner", "steps": [{"at": 1, "label": "Ask"}, {"at": 3, "label": "Approve"}]}, {"who": "Agent", "steps": [{"at": 2, "label": "Draft"}]}]}
{"type": "before-after", "before": ["Five days"], "after": ["Two days"]}
```

- `state` is `done`, `due`, `late`, `stopped`, or left out.
- A red line at the bottom of the page means it is not ready: too much text, or a mistake in the data. Tell me to look for it, because you may not see the page.
