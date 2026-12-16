# Needs my yes

The agent stops and asks me before each action below. It waits for my yes.

- Send: a sent message cannot be taken back.
- Publish or push: other people see it, and they may copy it.
- Delete: a deleted file may not come back.
- Spend: money that is spent may not come back.

This list is a rule. A rule is a request; the model can miss it.

## Before anything goes out

The agent runs one check and shows me the result before it asks for my yes.

- The check: [the command that tests the work, such as your test suite].
- Show: the command, its full output, and the exit code.
- If the check fails, stop. Do not ask for a yes yet.

The agent runs this check, so it is also a request; the agent can skip it. A passed check shows only what it tests, not the rest of the work.

## Log

After each yes, the agent adds one line under Entries. Newest first.

- Format: [date] · [action] · [who said yes] · [check result]
- Example (invented, not a real entry): 2027-01-15 · push to main · the owner · tests passed, exit 0

### Entries

[No entries yet.]
