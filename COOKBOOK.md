# Quoin cookbook

Eight pages, version 0.9.0. Built from `docs/cookbook.json`.

## 1. Get an app that can open a folder

*Install*

1. Use a computer, not a phone. A chat in the browser cannot save files to your folder.
2. Use ChatGPT? Install the ChatGPT desktop app and sign in. Choose Codex in the sidebar.

   ```
   chatgpt.com/download
   ```

3. Use Claude? Install the Claude desktop app and sign in. Open the Code tab. It needs a paid plan.

   ```
   claude.com/download
   ```

4. Make a new, empty folder in Documents. Name it Quoin.

**You see:** One app, signed in. One empty folder named Quoin.

## 2. Point your AI app at Quoin

*Install*

1. In the app, open the folder Quoin. In Claude, choose Local first.
2. Type this line and press Return:

   ```
   Set up Quoin in this folder from github.com/frankbesch/quoin-starter. Follow INSTALL.md.
   ```

3. The app may ask before it downloads or copies. Read each question, then choose.

**You see:** A list of the files it added. Then its first question: what is your name and role?

## 3. Answer up to eight questions

*Install*

1. Give short answers, one at a time. Skip any question you want.
2. Read the rulebook it drafts. Tell it which lines are wrong.
3. When it is right, type:

   ```
   The draft is right. Save it.
   ```

**You see:** Your rules, saved in the file quoin/RULEBOOK.md.

## 4. Prove that it works

*Install*

1. Open a new session in the same folder.
2. Type:

   ```
   What are my Quoin rules? Quote the file.
   ```

3. Open quoin/RULEBOOK.md yourself and compare.

**You see:** Your own rules, quoted back. If not, type: Read AGENTS.md first.

## 5. Ask for your old chats

*Bring your history*

1. ChatGPT, on the web: profile menu, Settings, Data controls. Under Export data, select Export, then Confirm export.
2. Claude, on the web or desktop: Settings, Privacy, Export data.
3. Ask early. ChatGPT can take up to 7 days. Each download link ends after 24 hours.

**You see:** A message with a download link. ChatGPT Business and Enterprise have no export button. A Claude work account needs its owner to allow it.

## 6. Keep what still matters

*Bring your history*

1. Unzip each export into its own folder, inside Quoin/history. If OneDrive or iCloud syncs Quoin, the export goes there too.
2. Type:

   ```
   import my history
   ```

3. Name the clients and topics to leave out. Then pick up to ten chats.
4. Approve each line before it is saved.

**You see:** Old rules, decisions and open work, now in files you own.

## 7. Four words run the day

*Use it every day*

1. Where did we stop, and what is next?

   ```
   start
   ```

2. Write the goal, files, finish line and test before the work.

   ```
   brief: your task
   ```

3. Run the test and show me the result.

   ```
   check
   ```

4. Save what we decided and what comes next.

   ```
   wrap
   ```

**You see:** Tomorrow, a new session starts where today stopped.

## 8. Make it yours

*Use it every day*

1. It made a mistake? Save the correction. A lesson that repeats becomes a rule.

   ```
   lesson: what to do instead
   ```

2. You made a choice? Save it.

   ```
   decision: what we chose
   ```

3. Once a week, test that it still reads your files.

   ```
   test
   ```

4. Rules are requests, so read the work. Keep client data out until you have read your app's data terms.

**You see:** Your copy starts to differ from the starter. That is the goal.
