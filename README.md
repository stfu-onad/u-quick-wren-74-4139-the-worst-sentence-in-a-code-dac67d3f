[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/stfu-onad/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/stfu-onad/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

# The Worst Sentence in a Code Review

The single most painful sentence you could hear in a code review,
written by a deterministic Python program to `/output/entry.txt`.

> I read your pull request twice and my only note is: this variable is named 'data' and so is the function, the file, and, I assume, your child.

## Why this line

- **Specific:** it names the concrete things a reviewer looks at — a
  pull request, a variable name, a function, a file.
- **Recognition laugh:** "read it twice" plus "my only note" is the
  dread setup; the naming complaint is one every reviewer has made.
- **Fresh angle:** the escalation — variable, function, file, child —
  instead of the stock "it doesn't compile" or "works on my machine".
- **One breath:** spoken as the sentence itself, no setup, no
  explanation tacked on.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```
