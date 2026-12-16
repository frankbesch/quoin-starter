# Needs my yes

The agent stops and asks me before each action below. It waits for my yes.

- Send: a sent message cannot be taken back.
- Publish or push: other people see it, and they may copy it.
- Delete: a deleted file may not come back.
- Spend: money that is spent may not come back.

This list is a rule. A rule is a request; the model can miss it.

## Before anything goes out

The agent runs one check and shows me the result before it asks for my yes.

- For code: run the tests. Show the command, its output and the exit code.
- For an email or a document: read it again. List each name, price and date, with the file it came from.
- Show the exact action, who receives it and what it costs.
- If the check fails, stop. Do not ask for a yes yet.

The agent runs this check, so it is also a request; the agent can skip it. A passed check shows only what it tests, not the rest of the work.

## Log

After each yes, the agent adds one line under Entries. After the action, it adds what happened: done, failed, cancelled or unknown. A yes does not prove that the action happened. Newest first.

- Format: [date] · [action] · [who said yes] · [check result] · [what happened]
- Example (invented, not a real entry): 2027-01-15 · push to main · the owner · tests passed, exit 0 · done

### Entries

[No entries yet.]
