"""Doubly linked playlist implementation."""

from .node import Song


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self._next_song_id = 1

    def add_to_end(self, title, artist):
        """Insert a song at the end of the playlist."""
        new_song = Song(song_id=self._next_song_id, title=title, artist=artist)
        self._next_song_id += 1

        if self.head is None:
            self.head = new_song
            self.tail = new_song
            self.current = new_song
            return new_song

        self.tail.next = new_song
        new_song.prev = self.tail
        self.tail = new_song
        return new_song

    def remove_by_title(self, title):
        """Remove the first song that matches the given title."""
        node = self.head

        while node is not None:
            if node.title.lower() == title.lower():
                previous_node = node.prev
                next_node = node.next

                if previous_node is not None:
                    previous_node.next = next_node
                else:
                    self.head = next_node

                if next_node is not None:
                    next_node.prev = previous_node
                else:
                    self.tail = previous_node

                if self.current is node:
                    if next_node is not None:
                        self.current = next_node
                    else:
                        self.current = previous_node

                node.prev = None
                node.next = None
                return True

            node = node.next

        return False

    def move_forward(self):
        """Move current pointer to the next song when possible."""
        if self.current is None:
            return None

        if self.current.next is not None:
            self.current = self.current.next

        return self.current

    def move_backward(self):
        """Move current pointer to the previous song when possible."""
        if self.current is None:
            return None

        if self.current.prev is not None:
            self.current = self.current.prev

        return self.current

    def find_by_id(self, song_id):
        """Find and return a song node by its unique identifier."""
        node = self.head
        while node is not None:
            if str(node.song_id) == str(song_id):
                return node
            node = node.next
        return None

    def _detach_node(self, node):
        """Detach a node from the linked structure without destroying it."""
        previous_node = node.prev
        next_node = node.next

        if previous_node is not None:
            previous_node.next = next_node
        else:
            self.head = next_node

        if next_node is not None:
            next_node.prev = previous_node
        else:
            self.tail = previous_node

        node.prev = None
        node.next = None

    def _insert_before(self, node_to_insert, reference_node):
        """Insert node_to_insert immediately before reference_node."""
        previous_node = reference_node.prev

        node_to_insert.next = reference_node
        node_to_insert.prev = previous_node
        reference_node.prev = node_to_insert

        if previous_node is not None:
            previous_node.next = node_to_insert
        else:
            self.head = node_to_insert

    def move_song_before(self, source_id, target_id):
        """Move one song node before another song node by id."""
        source_node = self.find_by_id(source_id)
        target_node = self.find_by_id(target_id)

        if source_node is None or target_node is None:
            return False

        if source_node is target_node:
            return False

        if source_node.next is target_node:
            return False

        self._detach_node(source_node)
        self._insert_before(source_node, target_node)
        return True

    def iter_songs(self):
        """Yield songs from head to tail without using array storage."""
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def is_empty(self):
        return self.head is None
