# Week 7 — Regular Expressions

## Overview
Focused on pattern matching in strings using regex. Problems included validating email formats, parsing usernames, and converting between date formats.

## Concepts Covered
- Basic regex syntax: character classes, quantifiers, anchors
- `re.search`, `re.match`, `re.sub`, `re.findall`
- Capture groups
- Validating structured input (emails, dates) against a pattern

## Tools Used
- Python 3.x
- `re`

## Key Takeaways
- Regex is powerful but easy to overuse — for simple checks, plain string methods are often more readable than a dense pattern
- Building a pattern incrementally (test one small piece at a time) was far less error-prone than trying to write the whole regex at once