# CS50P — Problem Sets

![Course](https://img.shields.io/badge/Course-CS50P-A31F34?style=flat-square)
![Language](https://img.shields.io/badge/Language-Python-blue?style=flat-square)
![Status](https://img.shields.io/badge/Problem%20Sets-Complete-brightgreen?style=flat-square)

Harvard's CS50P (Introduction to Programming with Python), completed end-to-end from Week 0 through Week 9. This repo contains all problem set solutions. The final project is tracked in a separate repository.

## Overview

| Week | Topic | Status |
|------|-------|--------|
| 0 | Functions, Variables | ✅ Complete |
| 1 | Conditionals | ✅ Complete |
| 2 | Loops | ✅ Complete |
| 3 | Exceptions | ✅ Complete |
| 4 | Libraries | ✅ Complete |
| 5 | Unit Tests | ✅ Complete |
| 6 | File I/O | ✅ Complete |
| 7 | Regular Expressions | ✅ Complete |
| 8 | Object-Oriented Programming | ✅ Complete |
| 9 | Et Cetera | Inomplete |

## Tech Stack

- **Language:** Python 3
- **Libraries:** `pytest`, `requests`, `Pillow`, `re`, `csv`, `math`, and other standard/third-party modules as required per week
- **Tools:** `pip`, `pytest`, VS Code, Git

## Topics Covered

- **Functions & variables** — writing and calling functions, basic I/O, formatted output
- **Conditionals** — if/elif/else logic, `match` statements, input validation
- **Loops** — `for`/`while` loops, nested loops, loop control
- **Exceptions** — try/except/else/finally, catching specific error types, defensive input handling
- **Libraries** — installing and using third-party packages from PyPI, working with external APIs
- **Unit tests** — writing testable functions, `pytest` conventions, testing expected failures
- **File I/O** — reading/writing files and CSVs, basic image manipulation with Pillow
- **Regular expressions** — pattern matching, capture groups, validating structured input
- **Object-oriented programming** — classes, encapsulation, `@property`, dunder methods, basic inheritance
- **Et cetera** — generators, comprehensions, decorators, and a first introduction to Flask

## Skills Gained

- Writing clean, testable Python functions with clear single responsibilities
- Defensive programming — validating input and handling errors without hiding real bugs
- Working with external APIs and third-party libraries by reading documentation rather than guessing
- Test-driven habits using `pytest`, applied directly to later personal projects
- File and data handling — CSV processing, image manipulation, structured text parsing with regex
- Object-oriented design — when a class is the right tool versus when a plain function is simpler
- A working first exposure to Flask, which became the direct foundation for the CS50x final project

## Repository Structure

```
cs50p-psets/
├── week0/
├── week1/
├── week2/
├── ...
├── week9/
└── final_project/
```

Each week's directory contains the corresponding problem set solutions, a short `README.md` covering that week's overview, concepts, tools, and takeaways, along with any required starter or data files.

## Setup

```bash
git clone https://github.com/rautroshan-sys/cs50p-psets.git
cd cs50p-psets
pip install -r requirements.txt   # if a given week/project needs third-party packages
```

Individual problems can be run directly with `python problem_name.py`. Weeks with tests can be run with `pytest test_problem_name.py`.