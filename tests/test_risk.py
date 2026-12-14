"""Risk label of each cleaner category (engine/risk.py): every id of every OS has a valid one."""
import sys
import unittest

from shaulacleaner.engine.risk import RISK, WHY, risk_of
from shaulacleaner.platform.linux import cleaner as linux
from shaulacleaner.platform.macos import cleaner as mac

VALID = {"safe", "review", "permanent"}


class Risk(unittest.TestCase):
    def test_every_id_has_a_valid_label(self):
        ids = set(linux.categories()) | set(mac.categories())
        if sys.platform == "win32":     # the Windows cleaner only loads on Windows
            from shaulacleaner.engine.removal import cleaner
            ids |= set(cleaner.categories())
        for i in ids:
            self.assertIn(i, RISK, i)           # a new category must get a label on purpose
            r, why = risk_of(i)
            self.assertIn(r, VALID)
            self.assertTrue(why)

    def test_recycle_and_trash_are_permanent(self):
        self.assertEqual(risk_of("recycle")[0], "permanent")
        self.assertEqual(risk_of("trash")[0], "permanent")

    def test_unknown_or_bad_value_is_review(self):
        self.assertEqual(risk_of("no_such_id")[0], "review")
        RISK["bad"] = "dangerous"
        try:
            self.assertEqual(risk_of("bad")[0], "review")
        finally:
            del RISK["bad"]
        self.assertEqual(set(WHY), VALID)


if __name__ == "__main__":
    unittest.main()
