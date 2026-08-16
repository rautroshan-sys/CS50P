# Week 9 — Et Cetera

No graded problem set this week — CS50P moves straight from Week 8 into the final project. This is a personal notes file covering the concepts from the "Et Cetera" lecture, kept for reference since they show up in real code (including my own projects) even without a submitted pset.

---

## Overview

Week 9 is a grab-bag of Python features that don't fit neatly into earlier weeks but are genuinely useful once you're writing real programs: list/dict/set comprehensions, unpacking, `*args`/`**kwargs`, ternary expressions, f-string formatting tricks, type hints, and a first look at generators and decorators.

---

## Concepts Covered

### 1. Comprehensions

A compact way to build a list, dict, or set from an existing iterable, replacing a multi-line loop with one expression.

```python
# Instead of:
squares = []
for n in range(10):
    squares.append(n ** 2)

# Comprehension:
squares = [n ** 2 for n in range(10)]
```

Dict and set comprehensions work the same way:
```python
lengths = {word: len(word) for word in ["cat", "elephant", "dog"]}
unique_lengths = {len(word) for word in ["cat", "elephant", "dog"]}
```

**Watch out:** a comprehension that's hard to read on one line should just be a regular loop instead. Readability beats compactness.

---

### 2. Unpacking

Assigning multiple variables from a single iterable in one line.

```python
first, second, *rest = [1, 2, 3, 4, 5]
# first = 1, second = 2, rest = [3, 4, 5]
```

Also used constantly in loops over pairs:
```python
for question, answer in flashcards:
    ...
```

---

### 3. `*args` and `**kwargs`

Let a function accept a variable number of positional or keyword arguments.

```python
def total(*numbers):
    return sum(numbers)

total(1, 2, 3)  # works with any number of arguments

def describe(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

describe(name="Roshan", age=20)
```

---

### 4. Ternary (conditional) expressions

A one-line if/else for simple value assignment.

```python
status = "adult" if age >= 18 else "minor"
```

Only use this for short, simple conditions — nesting ternaries or writing long logic in one line hurts readability fast.

---

### 5. f-string formatting tricks

Beyond basic `f"{value}"`, f-strings support inline formatting:

```python
price = 19.5
print(f"{price:.2f}")       # 19.50
print(f"{1000000:,}")       # 1,000,000
name = "roshan"
print(f"{name.title()}")    # Roshan
```

---

### 6. Type hints

Optional annotations that document what type a function expects and returns. Python doesn't enforce them at runtime — they're for readability and tooling (autocomplete, linters).

```python
def add(a: int, b: int) -> int:
    return a + b
```

Not required unless a project specifically asks for them (per my own code style, I skip these unless explicitly requested).

---

### 7. Generators

A function that produces values one at a time using `yield`, instead of building and returning a full list upfront. More memory-efficient for large or infinite sequences.

```python
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for number in count_up_to(5):
    print(number)
```

The key difference from a normal function: calling `count_up_to(5)` doesn't run the function immediately — it returns a generator object, and code only executes up to the next `yield` each time you ask for a value.

---

### 8. Decorators

A function that wraps another function to add behavior without changing its code.

```python
def announce(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@announce
def greet(name):
    print(f"Hello, {name}")

greet("Roshan")
# Output:
# Calling greet
# Hello, Roshan
```

`@announce` above `def greet` is shorthand for `greet = announce(greet)`.

---

## Key Takeaways

- Comprehensions are great for simple transformations, but a plain loop is still the right call once logic gets complicated — don't force one-liners
- `*args`/`**kwargs` show up constantly in real libraries (Flask routes, pytest fixtures) — recognizing the pattern matters more than memorizing syntax
- Generators matter for memory efficiency, not correctness — a list and a generator can produce the same values, but a generator doesn't hold them all in memory at once
- Decorators felt confusing the first time because of the nested-function pattern — the trick that made it click: a decorator is just a function that takes a function and returns a different function
- Type hints are optional documentation, not enforcement — Python will still run code that violates them

---

## Bullet Points to Remember

- `[x for x in y]` → list comprehension
- `{k: v for k, v in y}` → dict comprehension
- `*args` → variable positional arguments (tuple)
- `**kwargs` → variable keyword arguments (dict)
- `value_if_true if condition else value_if_false` → ternary
- `f"{value:.2f}"` → format to 2 decimal places
- `yield` → makes a function a generator, pauses/resumes instead of returning once
- `@decorator` above a function → wraps that function with extra behavior