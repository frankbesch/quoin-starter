# Install Quoin (written for an AI agent)

A person asked you to set up Quoin in the folder that is open now. Follow these steps in order. Use plain words. Say what you did after each step.

## 1. Check the folder

- Show the full path of the open folder. This folder is the target.
- If it is the home folder, the desktop or a folder of downloads, stop. Ask the person to make a new folder named `Quoin` and open that.
- If `quoin/RULEBOOK.md` is already there, Quoin is installed. Do not do steps 3 to 6. Go to "Update" below.
- If it holds other files, list them, hidden files too, and ask before you go on.
- Say what you will download, from where, and into which folder. Wait for a yes.

## 2. Get the files

Download into a new temporary folder, never straight into the target. Use whichever works:

- First choice: download and unzip `https://github.com/frankbesch/quoin-starter/archive/refs/tags/v0.12.0.zip`
- With git: `git clone --depth 1 --branch v0.12.0 https://github.com/frankbesch/quoin-starter.git`. On a Mac, use it only if `xcode-select -p` shows a path. Otherwise a window asks the person to install Apple's developer tools.

You only copy text files and two HTML pages. Do not run any script from the download. Do not install git or any other program for this. Do not change the app's permission settings. If your app blocks the download, ask the person for permission. If it still fails, ask them to download that zip in a browser and tell you where it is.

## 3. Copy the kit

- Copy everything inside `kit/` into the target, including the hidden files `.gitignore`, `history/.gitignore` and `.claude/commands/brain.md`. Copy nothing else.
- Never replace a file that is already there. List each one you skipped.
- If the target already has its own `.gitignore`, offer to add the kit's lines to it, so that chats, `inbox/` and `output/` stay out of git.
- If the target has its own `AGENTS.md`, do not replace it. Save the kit's `AGENTS.md` as `quoin/START.md`. Ask to add this line to the existing file: "Read quoin/START.md first." If there is no `CLAUDE.md`, copy the kit's.
- If the target has its own `CLAUDE.md`, do not replace it. Offer to add the lines from the kit's `CLAUDE.md` that start with `@`. If they have their own `AGENTS.md` too, add "Read quoin/START.md first." in place of `@AGENTS.md`.
- If the app does not let you write `.claude/commands/brain.md`, skip it and say so. The word `brain:` works without it.
- Do not copy the `.git` folder. Do not connect the target to this repository. The person's copy is private and their own.

## 4. Check the copy

Confirm that these files are in the target, and show the list. If you used `quoin/START.md` in step 3, it takes the place of `AGENTS.md`.

`.gitignore`, `AGENTS.md`, `CLAUDE.md`, `.claude/commands/brain.md`, `history/README.md`, `history/.gitignore`, `inbox/README.md`, and in `quoin/`: `RULEBOOK.md`, `HANDOFF.md`, `HANDOFF-OLD.md`, `DECISIONS.md`, `LESSONS.md`, `NEEDS-MY-YES.md`, `MODELS.md`, `EVALS.md`, `RETIRED.md`, `BRIEF.md`, `TEST.md`, `ROADMAP.md`, `VISUALS.md`, `DATA.md`, `recipes/README.md`, `pages/README.md`, `pages/page.html`, `pages/show.html`, and in `quoin/prompts/`: `prompts/interview.md`, `prompts/import-history.md`, `prompts/share.md`, `prompts/think-first.md`, `prompts/improve.md`, `prompts/brain.md`, `prompts/second.md`, `prompts/models.md`, `prompts/inbox.md`, `prompts/status.md`, `prompts/clean.md`.

Then remove only the temporary folder you made in step 2.

## 5. Start the interview

Read `quoin/prompts/interview.md` in the target and follow it. Ask the first question now. Do not explain the files first.

## 6. Finish

When the person says the draft is right, save it as `quoin/RULEBOOK.md`, in place of the template. Save the lines from question 4 in `quoin/NEEDS-MY-YES.md`. The saved file must not contain the text `[your name]`. If the person skipped it, write "the owner".

Then offer one more step: "Four short questions set which model does which job. Now, or later with the word models?" If now, follow `quoin/prompts/models.md`. Then say:

"Quoin is installed. Open a new session in this same folder and type: What are my Quoin rules? Quote the file."

## Update

Only for a folder that already has Quoin.

1. Find the person's copy of the kit's `AGENTS.md`. If `quoin/START.md` exists, that is the copy: update that file, and never replace their own `AGENTS.md` or `CLAUDE.md`. Show the installed version, from the last line of that copy, and the version in this repository's `VERSION` file.
2. Download as in step 2. List every kit file the person does not have yet. Add all of them after one yes: the new words in `AGENTS.md` need them.
3. For each file they do have, compare it with the kit. Show what changed, in plain words, and any change in how the agent behaves. Replace only the files the person approves.
4. If one of these exists, never replace it: `RULEBOOK.md`, `HANDOFF.md`, `DECISIONS.md`, `LESSONS.md`, `NEEDS-MY-YES.md`, `ROADMAP.md`, `DATA.md`, `VISUALS.md`, `MODELS.md`, `EVALS.md`, `HANDOFF-OLD.md`, `RETIRED.md`. If `VISUALS.md` has no size table, offer to add the kit's new sections and keep the person's look. If their `.gitignore` lacks a line from the kit's, such as `inbox/*` or `output/`, offer to add it. Never touch `history/`, `inbox/`, `output/`, a recipe, or any file the kit does not have. Those hold the person's own work.
5. If the person has their own `CLAUDE.md`, offer to add the lines from the kit's `CLAUDE.md` that start with `@quoin/` and are missing.
6. Do step 4 of the install: check the files and remove the temporary folder. Then ask the person to open a new session and type: What are my Quoin rules? Quote the file.
