# Week 8 — Object-Oriented Programming

## Overview
Introduced classes, objects, and encapsulation. Problems included building card/deck classes for a game and a simple type-safe class with validated properties.

## Concepts Covered
- Defining classes with `__init__`
- Instance attributes vs. class attributes
- `@property` and setters for validated attributes
- Dunder methods (`__str__`, `__repr__`, `__eq__`)
- Basic inheritance

## Tools Used
- Python 3.x

## Key Takeaways
- `@property` made it possible to validate data on assignment instead of trusting the caller — used this pattern directly in later projects for things like expense amounts
- Understanding when a class actually helps (grouping related state and behavior) versus when a plain function is simpler and clearer