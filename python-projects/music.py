"""Build a queue for a mood and save favourites locally."""
import sqlite3
from pathlib import Path

# Subjective listening notes, not measured audio features.
# Title, artist, mood, energy (1 to 5)
songs = [
    ("Eventually", "Tame Impala", "night", 2),
    ("Borderline", "Tame Impala", "night", 4),
    ("Space Song", "Beach House", "night", 1),
    ("After Dark", "Mr.Kitty", "night", 3),
    ("The Night We Met", "Lord Huron", "night", 1),
    ("Khairiyat", "Arijit Singh", "night", 2),
    ("Time", "Hans Zimmer", "focus", 3),
    ("Cornfield Chase", "Hans Zimmer", "focus", 2),
    ("Experience", "Ludovico Einaudi", "focus", 4),
    ("Avril 14th", "Aphex Twin", "focus", 1),
    ("A Walk", "Tycho", "focus", 3),
    ("Divenire", "Ludovico Einaudi", "focus", 3),
    ("Believer", "Imagine Dragons", "football", 4),
    ("Hall of Fame", "The Script", "football", 3),
    ("The Nights", "Avicii", "football", 4),
    ("Waka Waka", "Shakira", "football", 5),
    ("Zinda", "Siddharth Mahadevan", "football", 5),
    ("Badri Ki Dulhania", "Dev Negi and others", "football", 4),
]


def playlist(mood, energy):
    choices = [s for s in songs if s[2] == mood.strip().lower()]
    if not choices or energy not in range(1, 6):
        raise ValueError("Use night, focus or football and energy from 1 to 5.")
    choices.sort(key=lambda song: abs(song[3] - energy))
    queue = []
    artists = set()
    for title, artist, _, _ in choices:
        if artist not in artists:
            queue.append((title, artist))
            artists.add(artist)
    return queue[:4]


def save(db, song):
    db.execute("CREATE TABLE IF NOT EXISTS favourites "
               "(title TEXT, artist TEXT, PRIMARY KEY(title, artist))")
    db.execute("INSERT OR IGNORE INTO favourites VALUES (?, ?)", song)
    db.commit()


if __name__ == "__main__":
    try:
        mood = input("night / focus / football? ")
        queue = playlist(mood, int(input("Energy (1-5)? ")))
        for number, (title, artist) in enumerate(queue, 1):
            print(number, title, "-", artist)
        choice = input("Save a track number or press Enter to skip: ").strip()
        if choice:
            if choice not in [str(i) for i in range(1, len(queue) + 1)]:
                raise ValueError("Choose a listed number.")
            with sqlite3.connect(Path(__file__).with_name("music.db")) as db:
                save(db, queue[int(choice) - 1])
                print("Your favourites:")
                for title, artist in db.execute("SELECT * FROM favourites ORDER BY title"):
                    print(title, "-", artist)
    except ValueError as error:
        print(error)
