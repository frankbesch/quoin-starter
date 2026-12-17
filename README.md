# Quoin Starter

Your AI app forgets. Quoin gives it a memory you own: your rules, your decisions and your next steps, in plain text files on your computer.

Built-in memory belongs to one app. These files work in any app that can open a folder, and you can read and correct every line.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/folder-dark.svg">
  <img alt="Three AI apps read and write one folder of text files on your computer: rulebook, handoff, decisions and lessons." src="docs/img/folder-light.svg" width="760">
</picture>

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

## How it works

A prompt asks for one task. A harness is the standing system every prompt runs inside. Quoin is a small harness made of text files.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/harness-dark.svg">
  <img alt="A prompt, such as “Draft the Acme proposal”, sits inside the harness: rules, memory, checks and your yes." src="docs/img/harness-light.svg" width="760">
</picture>

### Every day: four words

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/day-dark.svg">
  <img alt="Type start, brief, check and wrap. Wrap saves to your files, and the next start reads them." src="docs/img/day-light.svg" width="760">
</picture>

### Bigger tasks: `brain:`

The same model can play all three roles. What matters is that the reviewer did not see the work being made.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/brain-dark.svg">
  <img alt="A planner splits the task, builders make the parts, and a reviewer who starts fresh looks for faults. You approve the plan and read the result." src="docs/img/brain-light.svg" width="760">
</picture>

### Your yes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/yes-dark.svg">
  <img alt="The app reads, drafts, builds and checks. It asks for your yes before it sends, publishes, deletes or spends. A rule is a request, and a model can miss it." src="docs/img/yes-light.svg" width="760">
</picture>

## What it makes

Each page opens in your browser and loads nothing from the internet. The examples are invented.

**`cards:` puts your open decisions on one page.** Pick, or accept the recommendations, then paste your answers back.

<img alt="A page with two decision cards. Each has a reason, a source, a recommended option and room for a note." src="docs/img/cards.png" width="700">

**`queue` shows everything open.** What is next comes first, and late work is marked.

<img alt="A queue page. The next action is at the top, marked late. Below it: one item that waits on a yes, one the agent can start, and one that waits on someone else." src="docs/img/queue.png" width="700">

**`show:` makes one page for a busy reader.** The title is the message, each fact has a source, and it ends on the decision.

<img alt="A one-page view with a headline, four dated steps, three facts with sources, a price table and the decision that is due." src="docs/img/one-page-view.png" width="700">

## Every word on one page

Click the picture for a [PDF you can print](docs/cheat-sheet.pdf).

<a href="docs/cheat-sheet.pdf"><img alt="The cheat sheet: 26 words to type, in six groups. The same words are in the table below." src="docs/img/cheat-sheet.png" width="900"></a>

<details>
<summary><b>The same words as a table</b></summary>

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

</details>

## Learn more

- The [cookbook](COOKBOOK.md) has eight short pages: install, bring in your old chats, and daily use. There is also a [PDF](docs/cookbook.pdf).
- The [guide](docs/guide.pdf) opens with a one-page summary, lists everything Quoin can do, then gives a recipe for each job.

## What you get

<details>
<summary><b>Every file, and what it holds</b></summary>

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

</details>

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

Issues and pull requests are welcome. Run `python3 tools/check.py` and `node tools/test_pages.mjs` first. `python3 tools/visuals.py` draws the diagrams. MIT license.
