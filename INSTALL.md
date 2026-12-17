# Install Quoin (written for an AI agent)

A person asked you to set up Quoin in the folder that is open now. Follow these steps in order. Use plain words. Say what you did after each step.

## 1. Check the folder

- Show the full path of the open folder. This folder is the target.
- If it is the home folder, the desktop or a folder of downloads, stop. Ask the person to make a new folder named `Quoin` and open that.
- If `quoin/RULEBOOK.md` is already there, Quoin is installed. Do not do steps 3 to 6. Go to "Update" below.
- If it holds other files, list them, hidden files too, and ask before you go on.

## 2. Get the files

Download into a new temporary folder, never straight into the target. Use whichever works:

- With git: `git clone --depth 1 --branch v0.11.0 https://github.com/frankbesch/quoin-starter.git`
- Without git: download and unzip `https://github.com/frankbesch/quoin-starter/archive/refs/tags/v0.11.0.zip`

You only copy text files and one HTML page. Do not run any script from the download. Do not install git or any other program for this. Do not change the app's permission settings. If your app blocks the download, ask the person for permission. If it still fails, ask them to download that zip in a browser and tell you where it is.

## 3. Copy the kit

- Copy everything inside `kit/` into the target, including the hidden files `.gitignore` and `history/.gitignore`. Copy nothing else.
- Never replace a file that is already there. List each one you skipped.
- If the target already has its own `AGENTS.md` or `CLAUDE.md`, do not replace it. Save the kit's `AGENTS.md` as `quoin/START.md`. Ask to add this line to the existing file: "Read quoin/START.md first." If they have their own `CLAUDE.md`, also offer to add the lines from the kit's `CLAUDE.md` that start with `@quoin/`. If only one of the two exists, copy the other one from the kit as usual, and ask to add the line to the existing one.
- Do not copy the `.git` folder. Do not connect the target to this repository. The person's copy is private and their own.

## 4. Check the copy

Confirm that these files are in the target, and show the list. If you used `quoin/START.md` in step 3, it takes the place of `AGENTS.md`.

`.gitignore`, `AGENTS.md`, `CLAUDE.md`, `history/README.md`, `history/.gitignore`, and in `quoin/`: `RULEBOOK.md`, `HANDOFF.md`, `DECISIONS.md`, `LESSONS.md`, `NEEDS-MY-YES.md`, `BRIEF.md`, `TEST.md`, `ROADMAP.md`, `VISUALS.md`, `DATA.md`, `recipes/README.md`, `pages/README.md`, `pages/page.html`, and in `quoin/prompts/`: `prompts/interview.md`, `prompts/import-history.md`, `prompts/share.md`, `prompts/think-first.md`, `prompts/improve.md`.

Then remove only the temporary folder you made in step 2.

## 5. Start the interview

Read `quoin/prompts/interview.md` in the target and follow it. Ask the first question now. Do not explain the files first.

## 6. Finish

When the person says the draft is right, save it as `quoin/RULEBOOK.md`, in place of the template. The saved file must not contain the text `[your name]`. If the person skipped it, write "the owner". Then say:

"Quoin is installed. Open a new session in this same folder and type: What are my Quoin rules? Quote the file."

## Update

Only for a folder that already has Quoin.

1. Find the person's copy of the kit's `AGENTS.md`. If `quoin/START.md` exists, that is the copy: update that file, and never replace their own `AGENTS.md` or `CLAUDE.md`. Show the installed version, from the last line of that copy, and the version in this repository's `VERSION` file.
2. Download as in step 2. List every kit file the person does not have yet. Add all of them after one yes: the new words in `AGENTS.md` need them.
3. For each file they do have, compare it with the kit. Show what changed, in plain words, and any change in how the agent behaves. Replace only the files the person approves.
4. If one of these exists, never replace it: `RULEBOOK.md`, `HANDOFF.md`, `DECISIONS.md`, `LESSONS.md`, `NEEDS-MY-YES.md`, `ROADMAP.md`, `DATA.md`, `VISUALS.md`. Never touch `history/`, `output/`, a recipe, or any file the kit does not have. Those hold the person's own work.
5. If the person has their own `CLAUDE.md`, offer to add the lines from the kit's `CLAUDE.md` that start with `@quoin/` and are missing.
6. Do step 4 of the install: check the files and remove the temporary folder. Then ask the person to open a new session and type: What are my Quoin rules? Quote the file.
