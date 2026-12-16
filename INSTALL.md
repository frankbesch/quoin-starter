# Install Quoin (written for an AI agent)

A person asked you to set up Quoin in the folder that is open now. Follow these steps in order. Use plain words. Say what you did after each step.

## 1. Check the folder

- Show the full path of the open folder. This folder is the target.
- If it is the home folder, the desktop or a folder of downloads, stop. Ask the person to make a new folder named `Quoin` and open that.
- If it already holds files, list them and ask before you go on.

## 2. Get the files

Download into a new temporary folder, never straight into the target. Use whichever works:

- With git: `git clone --depth 1 https://github.com/frankbesch/quoin-starter.git`
- Without git: download and unzip `https://github.com/frankbesch/quoin-starter/archive/refs/heads/main.zip`

Do not install git or any other program for this. If your app blocks the download, ask the person for permission. If it still fails, ask them to download that zip in a browser and tell you where it is.

## 3. Copy the kit

- Copy everything inside `kit/` into the target, including the hidden file `history/.gitignore`. Copy nothing else.
- Never replace a file that is already there. List each one you skipped.
- If the target already has its own `AGENTS.md` or `CLAUDE.md`, do not replace it. Save the kit's `AGENTS.md` as `quoin/START.md`. Ask to add this line to the existing file: "Read quoin/START.md first."
- Do not copy the `.git` folder. Do not connect the target to this repository. The person's copy is private and their own.

## 4. Check the copy

Confirm that these files are in the target, and show the list. If you used `quoin/START.md` in step 3, it takes the place of `AGENTS.md`.

`AGENTS.md`, `CLAUDE.md`, `history/README.md`, `history/.gitignore`, and in `quoin/`: `RULEBOOK.md`, `HANDOFF.md`, `DECISIONS.md`, `LESSONS.md`, `NEEDS-MY-YES.md`, `BRIEF.md`, `TEST.md`, `prompts/interview.md`, `prompts/import-history.md`.

Then remove only the temporary folder you made in step 2.

## 5. Start the interview

Read `quoin/prompts/interview.md` in the target and follow it. Ask the first question now. Do not explain the files first.

## 6. Finish

When the person says the draft is right, save it as `quoin/RULEBOOK.md`, in place of the template. The saved file must not contain the text `[your name]`. If the person skipped it, write "the owner". Then say:

"Quoin is installed. Open a new session in this same folder and type: What are my Quoin rules? Quote the file."
