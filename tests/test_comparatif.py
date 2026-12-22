"""Unit test for the alignment of the live journal in comparatif.py. No network, no file.
Needs numpy (installed for the forecast itself): skipped where only the standard library is available."""
import os
import sys
import unittest
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import comparatif
except ImportError:
    comparatif = None


@unittest.skipIf(comparatif is None, 'numpy not installed')
class JournalAlignmentTest(unittest.TestCase):
    def rows(self, made):
        """One run whose temperature equals the row number, for the 48 hours ending after it."""
        first = made.replace(minute=0) + timedelta(hours=1)
        ends = [first + timedelta(hours=i) for i in range(48)]
        H = {'heure_utc': [t.isoformat() for t in ends], 'probas': [None] * 48, 'pluie_proba': [0.1] * 48,
             'temperature': list(range(48)), 'vent_ms': [1.0] * 48, 'rafales_ms': list(range(48))}
        return ends, comparatif.gresil_hourly([{'made': made, 'heures': H}])

    def test_temperature_belongs_to_the_start_of_the_hour(self):
        ends, out = self.rows(datetime(2026, 12, 1, 6, 0, tzinfo=timezone.utc))
        # Row 30 ends at `ends[30]`: its gusts are those of that hour, its temperature is the one an hour earlier.
        self.assertEqual(out[ends[30]]['rafales'], 30)
        self.assertEqual(out[ends[29]]['temperature'], 30)

    def test_first_records_kept_the_end_of_the_hour(self):
        ends, out = self.rows(datetime(2026, 10, 9, 18, 0, tzinfo=timezone.utc))
        self.assertEqual(out[ends[30]]['temperature'], 30)


if __name__ == '__main__':
    unittest.main()
