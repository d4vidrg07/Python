from collections import namedtuple

import pytest

from browser_history import BrowserHistory
from linked_list import Client, MyList
from loan_register import LoanRegister
from music_playlist import Playlist
from task_list import TaskList

Loan = namedtuple("Loan", ["title", "days_overdue"])
Song = namedtuple("Song", ["title", "duration"])
Task = namedtuple("Task", ["name", "duration"])


def make_list(values):
    result = MyList()
    for value in values:
        result.add_last(value)
    return result


# ------------------------------------------------------------ MyList

def test_add_first_and_last():
    numbers = MyList()
    numbers.add_first(2)
    numbers.add_first(1)
    numbers.add_last(3)
    assert list(numbers.iter()) == [1, 2, 3]
    assert numbers.size == 3
    assert numbers.last.value == 3


@pytest.mark.parametrize("index, expected", [
    (0, [9, 1, 2, 3]),
    (1, [1, 9, 2, 3]),
    (3, [1, 2, 3, 9]),
])
def test_add_at(index, expected):
    numbers = make_list([1, 2, 3])
    numbers.add_at(9, index)
    assert list(numbers.iter()) == expected
    assert numbers.size == 4


def test_add_at_ignores_invalid_index():
    numbers = make_list([1])
    numbers.add_at(9, 5)
    numbers.add_at(9, -1)
    assert list(numbers.iter()) == [1]


def test_add_sorted():
    numbers = MyList()
    for value in [50, 10, 30, 30, 70]:
        numbers.add_sorted(value)
    assert list(numbers.iter()) == [10, 30, 30, 50, 70]
    assert numbers.last.value == 70


def test_remove_first_until_empty():
    numbers = make_list([1, 2])
    assert numbers.remove_first() == 1
    assert numbers.remove_first() == 2
    assert numbers.remove_first() is None
    assert numbers.size == 0
    assert numbers.last is None


def test_remove_at_middle_and_end():
    numbers = make_list([1, 2, 3, 4])
    numbers.remove_at(1)
    assert list(numbers.iter()) == [1, 3, 4]
    numbers.remove_at(2)
    assert list(numbers.iter()) == [1, 3]
    assert numbers.last.value == 3


def test_remove_value_in_the_middle():
    numbers = make_list([5, 10, 15])
    numbers.remove_value(10)
    assert list(numbers.iter()) == [5, 15]
    assert numbers.size == 2


def test_show_prints_clients(capsys):
    make_list([Client("Ana", 50), Client("Pepe", 30)]).show()
    assert capsys.readouterr().out == "[Ana: 50] -> [Pepe: 30] -> None\n"


# Known bugs of MyList. With strict=True the test suite fails as soon as one of
# them is fixed, as a reminder to delete the mark.

@pytest.mark.skip(reason="known bug: sum_values never moves to the next node, so it loops forever")
def test_sum_values():
    assert make_list([1, 2, 3]).sum_values() == 6


@pytest.mark.xfail(strict=True, reason="known bug: remove_last only returns the value for a one-element list")
def test_remove_last_returns_the_value():
    assert make_list([1, 2, 3]).remove_last() == 3


@pytest.mark.xfail(strict=True, reason="known bug: the size is not updated when the last element is removed")
def test_remove_last_updates_size_of_one_element_list():
    numbers = make_list([1])
    numbers.remove_last()
    assert numbers.size == 0


@pytest.mark.xfail(strict=True, reason="known bug: remove_at(0) does nothing")
def test_remove_at_start():
    numbers = make_list([1, 2])
    numbers.remove_at(0)
    assert list(numbers.iter()) == [2]


@pytest.mark.xfail(strict=True, raises=AttributeError, reason="known bug: index == size is accepted")
def test_remove_at_index_equal_to_size_is_out_of_range():
    numbers = make_list([1, 2])
    numbers.remove_at(2)
    assert list(numbers.iter()) == [1, 2]


@pytest.mark.xfail(strict=True, raises=AttributeError, reason="known bug: fails when every value matches")
def test_remove_value_when_every_value_matches():
    numbers = make_list([7, 7])
    numbers.remove_value(7)
    assert list(numbers.iter()) == []


@pytest.mark.xfail(strict=True, reason="known bug: remove_by_type checks the wrong node")
def test_remove_by_type():
    mixed = make_list([10, "a", "b", 20])
    mixed.remove_by_type(str)
    assert list(mixed.iter()) == [10, 20]


# ------------------------------------------------------------ applications

def test_browser_history_back_and_forward():
    history = BrowserHistory()
    assert history.current_url is None
    assert history.back() is False
    for url in ["a", "b", "c"]:
        history.visit(url)
    assert history.back() is True
    assert history.current_url == "b"
    assert history.forward() is True
    assert history.current_url == "c"
    assert history.forward() is False


def test_visiting_a_page_drops_the_forward_pages():
    history = BrowserHistory()
    for url in ["a", "b", "c"]:
        history.visit(url)
    history.back()
    history.back()
    history.visit("d")
    assert history.size == 2
    assert history.contains("a") and history.contains("d")
    assert not history.contains("b")


def test_loan_register_collects_two_per_overdue_day():
    register = LoanRegister()
    register.append_loan(Loan("late", 3))
    register.append_loan(Loan("on time", 0))
    assert register.attend_return().title == "late"
    assert register.attend_return().title == "on time"
    assert register.attend_return() is None
    assert register.penalties_collected == 6


def test_loan_register_separates_overdue_loans():
    register = LoanRegister()
    for loan in [Loan("a", 0), Loan("b", 2), Loan("c", 0), Loan("d", 1)]:
        register.append_loan(loan)
    overdue = register.separate_overdue()
    assert [overdue.attend_return().title for _ in range(2)] == ["b", "d"]
    assert [register.attend_return().title for _ in range(2)] == ["a", "c"]


def test_music_playlist():
    playlist = Playlist()
    for song in [Song("a", 100), Song("b", 200), Song("c", 50)]:
        playlist.add_song(song)
    assert playlist.get_song(1).title == "b"
    assert playlist.play_song(2).title == "c"
    assert playlist.play_song(9) is None
    playlist.add_song(Song("d", 10))
    assert playlist.get_song(2).title == "d"
    assert playlist.duration_left == 310
    assert playlist.duration_played == 50


def test_task_list():
    tasks = TaskList()
    assert tasks.task_completed(0) is None
    for task in [Task("a", 5), Task("b", 7), Task("c", 1)]:
        tasks.add_task(task)
    assert tasks.task_completed(1).name == "b"
    assert tasks.task_completed(0).name == "a"
    assert tasks.get_task(0).name == "c"
    assert tasks.time_left == 1
    assert tasks.time_spent == 12
