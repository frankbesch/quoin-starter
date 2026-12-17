# Visuals

How to show work to a busy reader. Say "show:" and a topic to use it.

## Pick the picture by the question

| The reader asks | Show |
|---|---|
| How much? | One big number, with its unit and date |
| Is it going up or down? | A line over time |
| Which is bigger? | `bars`, longest first |
| How does it work? | `flow`: boxes and arrows, left to right |
| What happens when? | `timeline` |
| Who does what? | `roles`: one line for each person |
| What changed? | `before-after` |
| How far along are we? | Done out of total, as a bar |
| What should we choose? | `compare`: two or three options, with the pick marked |

## One page for a decision maker

1. The title is the message, in one sentence. "Reports now take two days, not five" is a message. "Report update" is not.
2. One picture or table that proves the title.
3. Three facts at most. Each has a source and a date.
4. The decision you need, from whom, and by when.

## Rules

- Colors have one meaning: green is done, yellow is due, red is late or stopped. Write the word too, because some readers cannot see the color.
- Never invent a number. If a number is missing, write "not known yet" and say who has it.
- Mark an estimate as an estimate.
- Use the reader's words. Explain a short form the first time.
- Save the page as one HTML file in `output/`, so it opens in any browser. It must not load anything from the internet.

## Pick the size by where it is read

| Say | For | Size | Keep it under |
|---|---|---|---|
| page | Print, or send as a PDF. Use this if I do not say | Letter, 8.5 by 11 inches | 250 words |
| screen | A meeting, a shared screen, a slide | 16:9, 1920 by 1080 | 110 words |
| phone | One look on a phone, or a picture to forward | 390 by 844 | 70 words |
| ultra | One person at a very wide monitor | 3440 by 1440 | 200 words |

If it does not fit, cut words or choose a bigger size. Never make the text smaller.

## Make the page

Copy `quoin/pages/show.html` to `output/` and replace only its data block. `quoin/pages/README.md` has the data for each shape. If no shape answers the question, draw one simple picture yourself, in the same colors. For more kinds of diagram, two free tools are in the guide.

## Your look

Say "look:" and a brand, a color or a font to change this. Every page uses it.


- Name or logo text: [your company]
- Main color: [a color code such as #1f4e57, or leave it]
- Font: [a font, or leave the default]
