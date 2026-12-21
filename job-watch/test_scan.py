import unittest
from scan import matches, shortlist

class TestScan(unittest.TestCase):
    def test_entry(self):
        for title in ("Software Engineer I", "Python Developer Trainee", "Junior Web Developer", "QA Intern"):
            self.assertTrue(matches(title, "Hyderabad", ""))
        self.assertTrue(matches("Data Analyst", "India", "0–2 years"))

    def test_exclusions(self):
        for title in ("Staff Software Engineer", "Sr. Developer", "Marketing Associate", "Software Engineer II"):
            self.assertFalse(matches(title, "Chennai", "fresher"))
        self.assertFalse(matches("QA Intern", "Indiana", ""))
        self.assertFalse(matches("Developer", "Pune", "3 years required"))

    def test_seen_and_priority(self):
        a,b,c = [dict(key=k, location=l) for k,l in zip("abc", ["Pune","Mumbai","Hyderabad"])]
        self.assertEqual(shortlist([a,a,b,c], {"b"}), [c,a])
