# Brief

Before a task goes to an agent, write a brief with four lines. An agent with no history can follow it.

## Template

- Goal: [what the work is for, in one line]
- Files: [the files it may change, and no others]
- Done looks like: [what you will see when it is finished]
- Check to run: [the command or test that shows it works]

The agent returns the change and one line of proof: the check it ran and the result.

## Example (invented)

- Goal: Acme can decide on the invoice test this week.
- Files: output/acme-plan.html
- Done looks like: One page with the price, the dates and the one decision we need.
- Check to run: Match each price and date to the file it came from. List any that do not match.
