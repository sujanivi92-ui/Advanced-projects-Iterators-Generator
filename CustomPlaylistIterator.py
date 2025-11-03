class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        """Play next song and loop to start when reaching the end."""
        if not self.songs:
            raise StopIteration("No songs in playlist.")

        song = self.songs[self.index]
        self.index = (self.index + 1) % len(self.songs)  # Loop back
        return song

    def prev(self):
        """Play previous song and loop to the end if needed."""
        self.index = (self.index - 1) % len(self.songs)
        return self.songs[self.index]


# Sample playlist
playlist = ["Song A", "Song B", "Song C"]

player = PlaylistIterator(playlist)

print(next(player))  # Song A
print(next(player))  # Song B
print(next(player))  # Song C
print(next(player))  # Song A (loops)
print(player.prev()) # Song C (go back)
