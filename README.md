# Python Portfolio

Python exercises and exam solutions from my Computer Engineering degree at ULPGC (University of Las Palmas de Gran Canaria). Everything here is organized by topic.

## Contents

| Folder | What it covers |
|---|---|
| [`linked-lists/`](linked-lists) | Linked lists written from scratch: a generic singly linked list with insertion at the start, end, any position or in order, plus a browser history (doubly linked), a loan register, a music playlist and a task list. |
| [`oop/`](oop) | Object-oriented programming: classes, encapsulation with private attributes and properties, class attributes and class methods (bank account, transport card, orders, playlists, student enrollment). |
| [`algorithms/`](algorithms) | Links to exercises of the Algorithms and Programming course, which live in their own repository. |
| [`exams/`](exams) | Solutions to exam exercises: nested dictionaries ([`hardest-exam`](exams/hardest-exam)) and regular expressions with text file output ([`select-strs-regex`](exams/select-strs-regex)). |

## Running the tests

    pip install pytest
    python -m pytest

GitHub Actions runs the same tests on every pull request, with Python 3.10 and 3.13.

## Known issues

These are bugs in my own exercises. Each one has a test marked as an expected failure, so the test suite tells me when it is fixed.

- `linked-lists/linked_list.py`: `sum_values` never ends on a non-empty list, and `remove_last`, `remove_at`, `remove_value` and `remove_by_type` fail in some edge cases. `split`, `union` and `true_size` are not implemented yet.
- `oop/bank_account.py`: an account cannot be created, because the counter is declared with one name and used with another.
- `exams/hardest-exam`: an exam without any grades causes a division by zero.

## Notes

- The exercises are mine. The tests, the stand-in modules and the CI setup were prepared with the help of AI.
- `linked-lists/container_base.py` and `oop/course_data.py` are minimal stand-ins. The original base classes and data modules were provided by the course and are not published here.
- I also write the same kind of programs in Java: see [java-dsa](https://github.com/d4vidrg07/java-dsa).
