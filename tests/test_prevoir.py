"""Unit tests for prevoir.py, the live forecast.

No network and no file is read except ville.json (loaded by score.py at import): Open-Meteo, the station, the satellite,
the radar, the sharing image and the frozen models (run / load) are replaced by mocks. Every fixture is built inline;
expected values are worked out by hand in the comments.
Run from the repository root: python -m unittest discover -s tests -v
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import prevoir  # noqa: E402  (needs the repository root on sys.path)
import score  # noqa: E402


def utc(*args):
    return datetime(*args, tzinfo=timezone.utc)


def fake_run(name, rows):
    """Stand-in for the frozen models: one output per input row, shaped like prevoir.run's.
    Condition models always answer 'soleil'; every other model (rain probability, temperature, wind, gusts) 0.0."""
    if name.endswith('condition'):
        return [{'condition': 'soleil', 'probas': {'soleil': 1.0, 'mitigé': 0.0, 'couvert': 0.0, 'pluie': 0.0}}
                for _ in rows]
    return [0.0 for _ in rows]


def frozen_clock(now):
    """datetime class whose now() is fixed; the constructor and the rest are unchanged."""
    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return now.astimezone(tz) if tz else now
    return Clock


def hourly_block(first, n):
    """Open-Meteo hourly block of n hours from `first` (UTC), with a few plain values."""
    return {'time': [(first + timedelta(hours=i)).strftime('%Y-%m-%dT%H:%M') for i in range(n)],
            'temperature_2m': [10.0] * n, 'cloud_cover': [50] * n, 'precipitation': [0.0] * n}


def one_model_answers(first, n, model='ecmwf_ifs025'):
    """fetch_all stand-in: only `model` (hourly, trend and nowcast model at once) has hourly data, nothing else."""
    def fetch(models, block, variables, days):
        return {m: hourly_block(first, n) if block == 'hourly' and m == model else None for m in models}
    return fetch


def no_model_answers(models, block, variables, days):
    """fetch_all stand-in for a failed request: every model without data (what fetch_all returns when get fails)."""
    return {m: None for m in models}


@contextlib.contextmanager
def offline_main(now, fetch):
    """Everything main() reaches outside this file is mocked; yields the output path in a temporary folder."""
    with tempfile.TemporaryDirectory() as d, \
            mock.patch.object(prevoir, 'datetime', frozen_clock(now)), \
            mock.patch.object(prevoir, 'fetch_all', side_effect=fetch), \
            mock.patch.object(prevoir, 'run', side_effect=fake_run), \
            mock.patch.object(prevoir, 'load', return_value={'threshold': 0.38}), \
            mock.patch.object(prevoir, 'passees', return_value=[]), \
            mock.patch.object(prevoir.radar, 'record', return_value=None), \
            mock.patch.object(prevoir.vignette, 'draw'), \
            contextlib.redirect_stdout(io.StringIO()):
        yield os.path.join(d, 'prevision.json')


def run_main(now, fetch):
    with offline_main(now, fetch) as path:
        prevoir.main(path)
        with open(path) as f:
            return json.load(f)


class NoHourlyDataTest(unittest.TestCase):
    # When the hourly request fails, fetch_all returns None for every model and fcs is empty: every input row of
    # every frozen model is then all NaN, and the "forecast" would only be what the models answer to no data.

    def test_no_model_answering_publishes_nothing(self):
        with offline_main(utc(2026, 12, 8, 10, 7), no_model_answers) as path:
            with self.assertRaises(RuntimeError):
                prevoir.main(path)
            self.assertFalse(os.path.exists(path))

    def test_one_model_answering_is_still_published(self):
        out = run_main(utc(2026, 12, 8, 10, 7), one_model_answers(utc(2026, 12, 7, 0, 0), 240))
        self.assertTrue(out['heures'])
        self.assertNotIn('ecmwf_ifs025', out['modeles_absents'])
        self.assertIn('icon_eu', out['modeles_absents'])


class HalfDayAlreadyOverTest(unittest.TestCase):
    # demi_passee rebuilds a half-day from its 6 past hours (labelled by their start, 6-11 h for the morning).

    @staticmethod
    def morning(rains, ratio=0.3):
        return [{'heure': f'2026-12-08T{6 + i:02d}:00+01:00', 'condition': 'couvert', 'temperature': 5.0,
                 'pluie_mm': r, 'vent_kmh': 10.0, 'rafales_kmh': 20.0 + i, 'ratio': ratio,
                 'mesure': {'ciel': True, 'station': r is not None}} for i, r in enumerate(rains)]

    def test_rain_measured_is_kept_when_one_hour_is_missing(self):
        # 1 + 2 + 1.5 + 0 + 0.5 = 5 mm measured over the 5 known hours, the 3rd hour not (yet) given by the station.
        # 5 mm >= RAIN_BLOCK (0.5 mm) whatever fell in the missing hour, so the morning was rainy: 'pluie'.
        p = prevoir.demi_passee(self.morning([1.0, 2.0, None, 1.5, 0.0, 0.5]), 'matin')
        self.assertEqual(p['condition'], 'pluie')

    def test_no_rain_known_falls_back_to_the_sky(self):
        # No station at all (no MF_API_KEY): rain unknown, the sky decides. Mean ratio 0.3 < MIXED (0.4) -> 'couvert'.
        p = prevoir.demi_passee(self.morning([None] * 6), 'matin')
        self.assertEqual(p['condition'], 'couvert')
        self.assertEqual(p['rafales_kmh'], 25.0)   # max of 20..25
        self.assertTrue(p['passe'])

    def test_light_rain_known_stays_dry(self):
        # 0.1 + 0.2 = 0.3 mm < 0.5 mm: not a rainy half-day, the sky decides -> 'couvert'.
        p = prevoir.demi_passee(self.morning([0.1, None, 0.2, None, 0.0, 0.0]), 'matin')
        self.assertEqual(p['condition'], 'couvert')


if __name__ == '__main__':
    unittest.main()
