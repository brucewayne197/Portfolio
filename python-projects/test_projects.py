import sqlite3
import unittest
from movies import films, recommend
from music import playlist, save


class TestPicks(unittest.TestCase):
    def test_dune(self):
        self.assertEqual(recommend(" dune ")[0][0], "Dune Part Two")

    def test_reasons(self):
        for film in films:
            matches = recommend(film)
            self.assertTrue(matches)
            for name, tags in matches:
                self.assertNotEqual(name, film)
                self.assertTrue(tags)
                self.assertTrue(set(tags) <= set(films[name].split()))

    def test_unknown(self):
        with self.assertRaises(ValueError):
            recommend("missing")

    def test_energy(self):
        self.assertEqual(playlist("Night", 4)[0][0], "Borderline")

    def test_variety(self):
        for mood in ("night", "focus", "football"):
            self.assertEqual(len({a for _, a in playlist(mood, 3)}), 4)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            playlist("focus", 6)

    def test_save_once(self):
        with sqlite3.connect(":memory:") as db:
            song = playlist("football", 5)[0]
            save(db, song)
            save(db, song)
            self.assertEqual(db.execute("SELECT * FROM favourites").fetchall(), [song])
