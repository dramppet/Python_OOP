import re

class Music:
    def __init__(self, title: str, artist: str, lyrics: str) -> None:
        self.title = title
        self.artist = artist
        self.lyrics = lyrics

    def get_info(self) -> str:
        return f'{self.title} - {self.artist}'

    def play(self) -> str:
        return self.lyrics

    def change_artist(self, new_artist: str) -> None:
        if new_artist == self.artist:
            raise ValueError('This artist is already the same')

        self.artist = new_artist

    def get_word_count(self) -> int:
        return len(self.lyrics.split())

    def contains_word(self, word: str) -> bool:
        words = re.findall(r'\b\w+\b',self.lyrics.casefold())
        return word.casefold() in words

    def __str__(self):
        return self.get_info()

song = Music(
    "My Song",
    "John Smith",
    "Hello world, hello Python"
)

print(song.get_info())
print(song.play())
print(song.get_word_count())
print(song.contains_word("python"))
print(song.contains_word("Java"))

song.change_artist("David")
print(song)