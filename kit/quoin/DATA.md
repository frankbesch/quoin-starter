# Data

What the agent may read, and what may leave. Change any answer that is wrong for you, and add your own names at the end.

Anything the AI app reads goes to the company that runs the app. Another folder is safer, but it is not a wall: an app may be able to read it. Keep a file the app must never see in a place the app cannot open.

| Kind | Examples | May the agent read it? | May it be shared? |
|---|---|---|---|
| Open | Website text, public documents | Yes | Yes |
| Ours | Plans, notes, drafts | Yes | Ask me first |
| Client | Client files, names, numbers | Yes, for a task about that client. Otherwise ask me | Only with that client, after my yes. For `second:`, with another AI company, if I say yes to that text |
| Secret | Passwords, keys, bank and ID numbers | Never | Never |

## Rules for the agent

- If you are not sure which kind a file is, treat it as Client and ask.
- If you see a Secret, stop. Do not repeat it. Tell me which file it is in.
- Never put Client or Secret data in a web search.
- Never copy a Secret into a file in `quoin/`.

## Names to watch for

Before anything is shared, search for these names. The AI app reads this list in every session, so add a client name only if you accept that.

- [client or project name]
