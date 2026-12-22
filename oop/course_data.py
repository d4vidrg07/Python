"""Minimal stand-ins for the data modules provided by the course.

The original modules are course material and are not published here. All the
data below is made up so that the exercises in this folder can run.
"""


class Products:
    _data = {
        "P1": ("Keyboard", 20.0),
        "P2": ("Mouse", 9.5),
    }

    @classmethod
    def stock(cls, product_id):
        """Return (name, unit price), or None if it is not available."""
        return cls._data.get(product_id)


class Songs:
    _data = {
        "S1": ("First Song", "Band A", 180),
        "S2": ("Second Song", "Band B", 240),
    }

    @classmethod
    def info(cls, song_code):
        """Return (title, artist, seconds), or None if it does not exist."""
        return cls._data.get(song_code)


class Subjects:
    _data = {
        "CS1": ("Programming", 12, 10.0),
        "CS2": ("Databases", 12, 10.0),
        "CS3": ("Networks", 6, 20.0),
        "CS4": ("Statistics", 6, 20.0),
    }

    @classmethod
    def info(cls, subject_code):
        """Return (name, credits, price per credit), or None if it does not exist."""
        return cls._data.get(subject_code)
