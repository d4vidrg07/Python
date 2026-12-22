from course_data import Songs

class Playlist:

    _total_private = 0
    _private_by_creator = {}

    def __init__(self, name, creator):
        self.__name = name
        self.__creator = creator
        self.__public = True
        self.__songs = []

    @property
    def name(self):
        return self.__name

    @property
    def creator(self):
        return self.__creator

    @property
    def public(self):
        return self.__public

    @property
    def total_songs(self):
        return len(self.__songs)

    @property
    def total_duration(self):
        return sum(dur for _, dur in self.__songs)

    def add(self, song_code):
        if not self.__public:
            raise ValueError
        info = Songs.info(song_code)
        if info is None:
            raise ValueError
        _, _, duration = info
        self.__songs.append((song_code, duration))

    def make_private(self):
        if not self.__public:
            raise ValueError
        self.__public = False
        Playlist._total_private += 1
        Playlist._private_by_creator[self.__creator] = (
            Playlist._private_by_creator.get(self.__creator, 0) + 1
        )

    def __str__(self):
        status = "Public" if self.__public else "Private"
        return f"Playlist {self.__name} by {self.__creator}: {self.total_songs} songs - {status} - {self.total_duration}s"

    @classmethod
    def total_private_playlists(cls):
        return cls._total_private

    @classmethod
    def private_of(cls, creator):
        return cls._private_by_creator.get(creator, 0)
