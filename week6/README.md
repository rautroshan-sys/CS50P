# Week 6 — File I/O

## Overview
Covered reading from and writing to files, including CSV and image files. Problems included generating shirtificates on an image template and processing a CSV of student data.

## Concepts Covered
- `open()`, `with` context managers, read/write modes
- Reading and writing CSV files with the `csv` module
- Basic image manipulation with Pillow
- Working with file paths safely

## Tools Used
- Python 3.x
- `csv`
- `Pillow` (`PIL`)

## Key Takeaways
- The `with open(...) as f:` pattern is the right way to handle files — automatically closes them even if something fails partway through
- First real exposure to Pillow, which came back directly when building OCR/image handling later in the RAG project