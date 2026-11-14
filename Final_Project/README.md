# Flashcard Quiz

#### Video Demo: <https://youtu.be/-mgswX2TREc?si=L1ISH3cwmvUf8EuN>

#### Description:

Flashcard Quiz is a command-line application built in Python for my CS50P final project. It loads question-and-answer pairs from a plain text file, quizzes the user one question at a time, tracks the score, and shows which questions were answered incorrectly.

The project consists of three main files. `project.py` contains the program logic: `main` handles the deck and quiz flow, `load` reads questions and answers from the text file, `correct` checks answers while ignoring case and extra spaces, and `quiz` runs the interactive quiz and tracks missed questions. `test_project.py` contains `pytest` tests for the main functions, including edge cases such as blank lines and case-insensitive answers. `flashcards.txt` provides a sample deck.

I chose a simple `question|answer` format so flashcards can be easily created and edited in a text editor without needing a complicated format. The deck is shuffled before each quiz, and incorrect answers are collected and displayed at the end for review.

#### Features:

* Loads flashcards from a text file
* Randomizes questions
* Checks answers ignoring case and extra spaces
* Tracks the score
* Shows incorrect answers for review
* Includes pytest tests

#### Project Structure:

```text
Final_Project/
├── README.md
├── flashcards.txt
├── project.py
└── test_project.py
```

* `project.py` — Main application and quiz logic
* `test_project.py` — Tests for the project functions
* `flashcards.txt` — Sample question-and-answer deck
* `README.md` — Project documentation

This was CS50P.
