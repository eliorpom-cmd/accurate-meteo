"""Unit tests for piaf.py (rain nowcast recorder) and the station parser it shares a key with. No network."""
import base64
import contextlib
import io
import json
import os
import struct
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from unittest import mock

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import piaf  # noqa: E402  (needs the repository root on sys.path)
import prevoir  # noqa: E402

NOW = datetime(2026, 12, 23, 8, 37, 12, tzinfo=timezone.utc)


def tiff(a, rows_per_strip=20):
    """Same layout as the API: float64, strips of 20 rows, the last one padded to full size."""
    h, w = a.shape
    n = -(-h // rows_per_strip)
    size = rows_per_strip * w * 8
    data = a.astype('<f8').tobytes().ljust(n * size, b'\xff')
    offs = struct.pack(f'<{n}I', *(8 + i * size for i in range(n)))
    counts = struct.pack(f'<{n}I', *([size] * n))
    extra = 8 + len(data)
    ifd = extra + len(offs) + len(counts)
    entries = [(256, 3, 1, w), (257, 3, 1, h), (258, 3, 1, 64), (259, 3, 1, 1),
               (273, 4, n, extra), (279, 4, n, extra + len(offs)), (339, 3, 1, 3)]
    return (struct.pack('<2sHI', b'II', 42, ifd) + data + offs + counts + struct.pack('<H', len(entries))
            + b''.join(struct.pack('<HHII', *e) for e in entries) + bytes(4))


class Piaf(unittest.TestCase):
    def test_tiff_with_padded_last_strip(self):
        a = np.arange(49 * 49, dtype=float).reshape(49, 49)
        np.testing.assert_array_equal(piaf.read_tiff(tiff(a)), a)

    def test_not_a_tiff(self):
        with self.assertRaises(ValueError):
            piaf.read_tiff(b'<?xml version="1.0"?>')

    def test_summary(self):
        a = np.zeros((49, 49))
        a[24, 24], a[23, 25] = 1.2, 2.5     # station pixel, then its north-east neighbour
        a[:4, :4] = 0.8                     # north-west cell
        s = piaf.summary(a)
        self.assertEqual((s['station_mm'], s['max3_mm']), (1.2, 2.5))
        g = np.frombuffer(base64.b64decode(s['grille']), '<u2').reshape(12, 12)
        self.assertEqual(g[0, 0], 80)
        self.assertEqual(g[6, 6], 8)        # 1.2 / 16 = 0.075 mm → 8 hundredths (rounded half to even)

    def test_unexpected_grid(self):
        with self.assertRaises(ValueError):
            piaf.summary(np.zeros((48, 49)))

    def test_record_falls_back_to_the_previous_run(self):
        # 08:37 → 08:30 tried first (not published), then 08:25
        def get(run, lead, key):
            if run.minute == 30:
                raise subprocess.CalledProcessError(22, 'curl')
            return np.full((49, 49), lead / 900)
        with mock.patch.dict(os.environ, MF_API_KEY='k'), mock.patch.object(piaf, '_get', get):
            r = piaf.record(NOW)
        self.assertEqual(r['passage_utc'], '2026-12-23T08:25+00:00')
        self.assertEqual([q['station_mm'] for q in r['quarts']], [float(i) for i in range(1, 13)])

    def test_record_never_raises_nor_leaks_the_key(self):
        out = io.StringIO()
        with mock.patch.dict(os.environ, MF_API_KEY='s3cret'), contextlib.redirect_stdout(out), \
                mock.patch.object(piaf, '_get', side_effect=ValueError('s3cret')):
            self.assertIsNone(piaf.record(NOW))
        self.assertNotIn('s3cret', out.getvalue())

    def test_no_key(self):
        with mock.patch.dict(os.environ), mock.patch.object(piaf, '_get') as get:
            os.environ.pop('MF_API_KEY', None)
            self.assertIsNone(piaf.record(NOW))
            get.assert_not_called()


class Station(unittest.TestCase):
    def test_v2_fields(self):
        t = datetime(2026, 12, 23, 5, tzinfo=timezone.utc)
        row = {'validity_time': '2026-12-23T05:00:00Z', 't': 278.75, 'rr1': 0, 'ff': 2.2, 'fxy': 2.4, 'raf': 4.1}
        done = mock.Mock(stdout=json.dumps([row]).encode())
        with mock.patch.dict(os.environ, MF_API_KEY='k'), mock.patch.object(prevoir.subprocess, 'run', return_value=done):
            o = prevoir.station_hour(t)
        self.assertAlmostEqual(o['temperature'], 5.6)
        self.assertEqual((o['pluie_mm'], o['vent'], o['rafales']), (0.0, 2.2, 4.1))


if __name__ == '__main__':
    unittest.main()
