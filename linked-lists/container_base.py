"""Minimal stand-ins for the base containers provided by the course.

The original classes are course material and are not published here. These were
written only so that the exercises in this folder can run; each one has the
`Node` that the matching exercise expects.
"""


class UrlContainer:
    """Doubly linked nodes holding a URL (browser_history.py)."""

    class Node:
        def __init__(self, url):
            self.url = url
            self.prev = None
            self.next = None

    def __init__(self):
        self.first = None
        self.current = None


class LoanContainer:
    """Singly linked nodes holding a loan (loan_register.py)."""

    class Node:
        def __init__(self, loan):
            self.loan = loan
            self.next = None

    def __init__(self):
        self.first = None
        self.last = None


class SongContainer:
    """Singly linked nodes holding a song (music_playlist.py)."""

    class Node:
        def __init__(self, song):
            self.song = song
            self.next = None

    def __init__(self):
        self.first = None
        self.last = None


class TaskContainer:
    """Singly linked nodes holding a task (task_list.py)."""

    class Node:
        def __init__(self, task):
            self.task = task
            self.next = None

    def __init__(self):
        self.first = None
