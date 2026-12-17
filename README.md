# Quoin Starter

Your AI app forgets. Quoin gives it a memory you own: your rules, your decisions and your next steps, in plain text files on your computer.

Built-in memory belongs to one app. These files work in any app that can open a folder, and you can read and correct every line.

It works with any AI app that reads `AGENTS.md` or `CLAUDE.md`. Change the app or the model, and the files stay yours.

## Install: one line

1. Make a new, empty folder named `Quoin`. Put it outside Documents and Desktop if OneDrive or iCloud syncs them.
2. Open it in your AI app: Codex in the ChatGPT desktop app, or the Code tab in the Claude desktop app.
3. Type this line:

```
Set up Quoin in this folder from github.com/frankbesch/quoin-starter. Follow INSTALL.md.
```

The app asks before it downloads and copies. It then asks you up to eight questions and drafts your rulebook. You correct it and say when to save.

You do not need a GitHub account. The steps your app follows are in [INSTALL.md](INSTALL.md); read them first if you like.

## The cookbook

[COOKBOOK.md](COOKBOOK.md) has eight short pages: install, bring in your old chats, and daily use. There is also a [PDF](docs/cookbook.pdf).

## The guide and the cheat sheet

The [guide](docs/guide.pdf) opens with a one-page summary, then lists everything Quoin can do, then gives a recipe for each job. The [cheat sheet](docs/cheat-sheet.pdf) puts every word on one page.

## Use it every day

| Type | What happens |
|---|---|
| `start` | It says where you stopped, what is open and what comes next. |
| `brief: your task` | It writes four lines before the work: goal, files, finish line, test. |
| `check` | It runs the test and shows the result. |
| `wrap` | It saves what was decided and what comes next. |
| `brain: a task` | It plans the task, builds it in parts and has a fresh reviewer check it. |
| `second: a file` | It asks another AI company's model for a critique, after your yes. |
| `models` | It sets which model and how much effort each job gets. |
| `capture: a note` | It saves the note to sort later. |
| `inbox` | It proposes a place for each thing you dropped in `inbox/`. |
| `map` | It shows the goal, what is done and the next step. Use `map: a project` for more than one. |
| `show: a topic` | It makes a one-page view for a busy reader, for paper, a screen or a phone. |
| `cards: a topic` | It puts open decisions on one page with buttons. Pick, or accept all its recommendations. |
| `answers: paste or file` | It records your picks from that page. |
| `queue` | It makes one page of everything open: what waits on you, what is next, what is late. |
| `look: your brand` | It sets your name, color and font for every page. |
| `share: a file` | It makes a cleaned copy for you to check. It can miss things. You send it. |
| `think: a question` | It asks what you think before it answers. |
| `recipe: a name` | It saves a task as steps, then runs it by name. |
| `improve` | Once a week, it proposes small changes. |
| `decision: ...` | It saves a choice. |
| `lesson: ...` | It saves a correction. When a lesson repeats, it proposes a rule. |
| `import my history` | It finds what still matters in your exported chats. |
| `test` | In a new session, it shows whether your files are being read. `test: habits` tests five habits. |
| `status` | It makes one page: is the system healthy, what is in it, what is old. |
| `clean` | It finds rules that repeat, disagree or no longer help. |

## What you get

| File | What it holds |
|---|---|
| `AGENTS.md` | What the app reads first. It points to the rest. |
| `CLAUDE.md` | It loads `AGENTS.md` and your main files in the Claude app. |
| `quoin/RULEBOOK.md` | Who you are, how to work, what counts as done. |
| `quoin/HANDOFF.md` | Where the last session stopped. |
| `quoin/DECISIONS.md` | Choices that still hold. |
| `quoin/LESSONS.md` | Corrections, so the same mistake does not return. |
| `quoin/NEEDS-MY-YES.md` | Send, publish, delete, spend: the app asks first. |
| `quoin/BRIEF.md` | Four lines to write before a task. |
| `quoin/TEST.md` | Questions that show the files are in use. |
| `quoin/ROADMAP.md` | The goal, the stages and the next step. |
| `quoin/VISUALS.md` | How to show work to a busy reader, and your look. |
| `quoin/DATA.md` | What the app may read, and what may leave. |
| `quoin/MODELS.md` | Which model does which job. |
| `quoin/EVALS.md` | Five tests of its habits, and the results. |
| `quoin/HANDOFF-OLD.md`, `quoin/RETIRED.md` | Old handoffs and retired rules. Nothing is lost. |
| `quoin/recipes/` | Tasks you saved as steps. |
| `quoin/pages/` | The pages for decision cards, the queue, status and one-page views. They run in your browser and load nothing from the internet. |
| `quoin/prompts/` | The interview, the history import, share, think first, improve, and the steps behind the other words. |
| `inbox/` | What you drop, until you sort it. |
| `.claude/commands/brain.md` | Lets you type `/brain` in the Claude app. |
| `history/` | Your exported chats. |
| `.gitignore` | Keeps exported chats, `inbox/` and `output/` out of git. |

## Keep your copy private

Your copy will hold your own decisions. Do not fork this repository for daily use: a fork of a public repository is public. The install makes a separate copy with no link back here. If you want yours on GitHub, make a new private repository. Git leaves out the exported chats and everything in `inbox/` and `output/`, so back those up another way. Your rules, decisions and handoffs go in, so keep that repository private.

## Update or remove it

To update, type the install line again in the same folder. It shows what changed and never replaces your rules, decisions or handoffs.

To remove it, keep the files you want, then delete `AGENTS.md`, `CLAUDE.md`, `.gitignore`, `.claude/commands/brain.md`, `quoin/`, `inbox/` and `history/`. Keep or delete `output/`, which holds the pages you made. If you added "Read quoin/START.md first." to your own file, delete that line.

## What it does not do

- It enforces nothing. A rule is a request, and a model can miss it. Read the work, and keep your own yes on what cannot be undone.
- It does not keep data on your computer by itself. What your AI app reads goes to the company that runs that app. Read its data terms before you add client data.
- It is a small, generic starter. It is not a copy of my own system.

## Change it

Issues and pull requests are welcome. Run `python3 tools/check.py` and `node tools/test_pages.mjs` first. MIT license.
