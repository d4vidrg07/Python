# Python

Python exercises and a couple of exam solutions from my Computer Engineering degree at ULPGC (University of Las Palmas de Gran Canaria).

## Contents

| Folder | What it covers |
|---|---|
| [`linked-lists/`](linked-lists) | A singly linked list, a browser history (doubly linked), a loan register, a music playlist and a task list. |
| [`oop/`](oop) | Class exercises: bank account, transport card, orders, playlists and student enrollment. |
| [`exams/`](exams) | Two exam exercises: [`hardest-exam`](exams/hardest-exam) (dictionaries) and [`select-strs-regex`](exams/select-strs-regex) (regular expressions). |

## Example

`python linked-lists/linked_list.py` builds a few lists, adds and removes elements, and draws them:

    [5] -> [10] -> [15] -> [20] -> [30] -> None
    Size: 5
    Removed: 5
    [10] -> [20] -> [30] -> None
    [10] -> [30] -> [50] -> None
    [Ana: 50] -> [Pepe: 30] -> None

The third list is filled with `add_sorted`, which keeps the values in order.

## Running the tests

    pip install pytest
    python -m pytest

GitHub Actions runs the same tests on every pull request, with Python 3.10 and 3.13.

## Known issues

Bugs I haven't fixed yet. Each one has a test marked as an expected failure.

- `linked-lists/linked_list.py`: `sum_values` never ends on a non-empty list, and `remove_last`, `remove_at`, `remove_value` and `remove_by_type` fail in some edge cases. `split`, `union` and `true_size` are not implemented yet.
- `oop/bank_account.py`: an account cannot be created, because the counter is declared with one name and used with another.
- `exams/hardest-exam`: an exam without any grades causes a division by zero.

## Notes

- The exercises are mine. The tests, the stand-in modules and the CI setup were prepared with the help of AI.
- `linked-lists/container_base.py` and `oop/course_data.py` are minimal stand-ins. The original base classes and data modules were provided by the course and are not published here.
- Related repositories: [Java](https://github.com/d4vidrg07/java-dsa) and [Algorithms and Programming](https://github.com/d4vidrg07/Algorithms-and-Programming). The [`algorithms/`](algorithms) folder only links to the second one.
