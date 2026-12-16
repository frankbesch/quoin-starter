# Brief

Before a task goes to an agent, write a brief with four lines. An agent with no history can follow it.

## Template

- Goal: [what the work is for, in one line]
- Files: [the files it may change, and no others]
- Done looks like: [what you will see when it is finished]
- Check to run: [the command or test that shows it works]

The agent returns the change and one line of proof: the check it ran and the result.

## Example (invented)

- Goal: Add a date filter to the weekly report.
- Files: reports/weekly.py, tests/test_weekly.py
- Done looks like: The report shows only the dates the user picks.
- Check to run: the test suite, with one new test for the filter.
