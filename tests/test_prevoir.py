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


class RainAcrossMidnightTest(unittest.TestCase):
    # Open-Meteo's forecast_days counts UTC days: with one day, the 15-minute rain stops at 23:45 UTC. The next 3 hours
    # (9 slots of 20 min, each also reading the slot after it) then ran out of data every evening.

    @staticmethod
    def answers(now, model='meteofrance_arome_france'):
        """Hourly and 15-minute rain for one model, covering exactly the days asked for (yesterday + `days`)."""
        first = now.replace(hour=0, minute=0) - timedelta(days=1)

        def fetch(models, block, variables, days):
            n = (1 + days) * (24 if block == 'hourly' else 96)
            step = timedelta(hours=1) if block == 'hourly' else timedelta(minutes=15)
            data = hourly_block(first, n) if block == 'hourly' else {
                'time': [(first + step * i).strftime('%Y-%m-%dT%H:%M') for i in range(n)], 'precipitation': [0.1] * n}
            return {m: data if m == model else None for m in models}
        return fetch

    def test_every_slot_has_rain_data_late_in_the_utc_day(self):
        now, seen = utc(2026, 12, 8, 23, 30), {}

        def spy(name, rows):
            seen[name] = rows
            return fake_run(name, rows)
        with offline_main(now, self.answers(now)) as path, mock.patch.object(prevoir, 'run', side_effect=spy):
            prevoir.main(path)
        first = 3 + score.NOWCAST_MODELS.index('meteofrance_arome_france') * (3 + len(prevoir.modeles.NOW_CTX))
        for row in seen['pluie2h']:   # rain of the previous, current and next slot: 20 min at 0.1 mm per 15 min
            for v in row[first:first + 3]:
                self.assertAlmostEqual(v, 0.1 * 20 / 15)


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


class PastHoursTest(unittest.TestCase):
    # 15 June 2026, 10:30 UTC = 12:30 in Paris (UTC+2): the past hours run from 6 h local = 04:00 UTC to 10:00 UTC,
    # 7 keys (hour ends) giving 6 hours labelled by their start, 06:00 to 11:00 local.
    # The satellite has published nothing yet, so no hour has a measured sky. Sun elevation at mid-hour (score.sky_info):
    # 03:30 UTC -3.5° (night), 04:30 UTC 5.4° (low sun), then above 15°: daylight.
    NOW = utc(2026, 6, 15, 10, 30)

    @staticmethod
    def station(rain_by_end):
        return lambda k: {'temperature': 15.0, 'pluie_mm': rain_by_end.get(k, 0.0), 'vent': 2.0, 'rafales': 5.0}

    def past(self, rain_by_end):
        with mock.patch.object(prevoir, 'run', side_effect=fake_run), \
                mock.patch.object(prevoir, 'sky_today', return_value={}), \
                mock.patch.object(prevoir, 'station_hour', side_effect=self.station(rain_by_end)):
            return prevoir.passees(self.NOW, {}, score.HOURLY_MODELS)

    def test_labels(self):
        hs = self.past({})
        self.assertEqual([h['heure'] for h in hs], [f'2026-06-15T{h:02d}:00+02:00' for h in range(6, 12)])

    def test_rain_measured_by_the_station_in_daylight_without_satellite(self):
        # Hour ending 10:00 UTC (labelled 11:00 local): 3 mm measured >= RAIN_HOUR (0.2 mm). The sky is unknown,
        # the model said 'soleil': the hour that was measured rainy must read 'pluie', as the night hours already do.
        last = self.past({utc(2026, 6, 15, 10): 3.0})[-1]
        self.assertEqual(last['heure'], '2026-06-15T11:00+02:00')
        self.assertEqual(last['pluie_mm'], 3.0)
        self.assertEqual(last['condition'], 'pluie')

    def test_rain_measured_at_low_sun(self):
        # Hour ending 05:00 UTC (labelled 06:00 local), sun at 5.4°: no sky ratio possible, 0.4 mm measured -> 'pluie'.
        first = self.past({utc(2026, 6, 15, 5): 0.4})[0]
        self.assertEqual(first['heure'], '2026-06-15T06:00+02:00')
        self.assertEqual(first['condition'], 'pluie')

    def test_dry_hour_keeps_the_forecast_sky(self):
        # 0 mm everywhere: the forecast sky ('soleil' from the mocked model) is kept.
        self.assertEqual({h['condition'] for h in self.past({})}, {'soleil'})


class HorizonTest(unittest.TestCase):
    # Hourly forecast "until the end of the 7th day": hours labelled by their start, so the last one is 23:00 (23-24 h)
    # of today + 7 days in Paris.

    def test_last_hour_of_the_last_day(self):
        # 8 Dec 2026, 10:07 UTC = 11:07 in Paris (UTC+1). First hour 11:00 (the current one), last day 15 Dec.
        # 11:00..23:00 on the 8th = 13 hours, then 7 full days of 24 = 168: 181 hours, the last labelled 23:00 on the 15th.
        hs = run_main(utc(2026, 12, 8, 10, 7), one_model_answers(utc(2026, 12, 7, 0, 0), 240))['heures']
        self.assertEqual(hs[0]['heure'], '2026-12-08T11:00+01:00')
        self.assertEqual(hs[-1]['heure'], '2026-12-15T23:00+01:00')
        self.assertEqual(len(hs), 181)

    def test_last_hour_on_the_autumn_clock_change(self):
        # 18 Oct 2026, 10:00 UTC = 12:00 in Paris (UTC+2). Last day: Sunday 25 Oct, clocks go back at 3 h, 25 hours long.
        # 12:00..23:00 on the 18th = 12, 19..24 Oct = 6 x 24 = 144, 25 Oct = 25: 181 hours, all labels different.
        hs = run_main(utc(2026, 10, 18, 10, 0), one_model_answers(utc(2026, 10, 17, 0, 0), 240))['heures']
        labels = [h['heure'] for h in hs]
        self.assertEqual(labels[-1], '2026-10-25T23:00+01:00')
        self.assertEqual(len(labels), 181)
        self.assertEqual(len(set(labels)), 181)
        self.assertIn('2026-10-25T02:00+02:00', labels)
        self.assertIn('2026-10-25T02:00+01:00', labels)


if __name__ == '__main__':
    unittest.main()
