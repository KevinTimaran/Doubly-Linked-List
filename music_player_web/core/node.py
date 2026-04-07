"""Song node model for a doubly linked list."""


class Song:
    def __init__(self, song_id, title, artist):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.prev = None
        self.next = None
