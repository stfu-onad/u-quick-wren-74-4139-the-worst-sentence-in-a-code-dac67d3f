#!/usr/bin/env python3
"""The Worst Sentence in a Code Review: writes the line to /output/entry.txt.

One line, 142 characters: the reviewer read the PR twice and found
only one thing wrong — everything is named 'data'. The escalation from
variable to function to file to child is the whole joke.
"""

import os

LINE = "I read your pull request twice and my only note is: this variable is named 'data' and so is the function, the file, and, I assume, your child."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
