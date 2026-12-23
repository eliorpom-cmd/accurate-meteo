"""PIAF, Météo-France's rain nowcast (radar extrapolation merged with AROME-PI, 0.01°, a run every 5 minutes),
recorded live to judge later whether it beats our own next-hours rain. The API keeps the last 4 days only.

Each hourly journal record keeps one run: rain totals (mm) of the next 12 quarters of an hour. Per quarter: the station
pixel, the 3×3 maximum around it, and a 12×12 grid of 4×4-pixel means (≈4.4 × 3.2 km cells, ≈50 × 38 km around the
station), stored as base64 little-endian uint16 hundredths of a mm, row by row from the north-west corner
(decode: np.frombuffer(base64.b64decode(g), '<u2') / 100).

Needs MF_API_KEY, with a subscription to "PrevisionImmediatePrecipitations" on portail-api.meteofrance.fr.
Usage (test): MF_API_KEY=… python3 piaf.py
"""
import base64, os, struct, subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import numpy as np
import score

WCS = 'https://api.meteofrance.fr/pro/piaf/1.0/wcs/MF-NWP-HIGHRES-PIAF-001-FRANCE-WCS/GetCoverage'
FIELD = 'TOTAL_PRECIPITATION_RATE__GROUND_OR_WATER_SURFACE'   # a total in mm over the period, despite its name
STEP, LEADS = 0.01, range(900, 10801, 900)                    # seconds after the run, end of each quarter
CROP, CELL = 48, 4
TYPES = {1: 'B', 2: 'c', 3: 'H', 4: 'I', 5: 'II', 11: 'f', 12: 'd', 16: 'Q'}


def read_tiff(b):
    """Uncompressed little-endian float64 TIFF → array, north row first (Pillow cannot read 64-bit floats)."""
    if b[:4] != b'II*\0':
        raise ValueError('not a little-endian TIFF')
    at, = struct.unpack_from('<I', b, 4)
    n, = struct.unpack_from('<H', b, at)
    tags = {}
    for i in range(n):
        e = at + 2 + 12 * i
        tag, kind, count = struct.unpack_from('<HHI', b, e)
        fmt = '<' + TYPES.get(kind, 'c') * count
        pos = e + 8 if struct.calcsize(fmt) <= 4 else struct.unpack_from('<I', b, e + 8)[0]
        if tag in (256, 257, 258, 259, 273, 279, 339):
            tags[tag] = struct.unpack_from(fmt, b, pos)
    if tags[258] != (64,) or tags.get(259, (1,)) != (1,) or tags.get(339) != (3,):
        raise ValueError('unexpected TIFF encoding')
    data = b''.join(b[o:o + c] for o, c in zip(tags[273], tags[279]))
    h, w = tags[257][0], tags[256][0]
    return np.frombuffer(data[:h * w * 8], '<f8').reshape(h, w)   # the last strip is padded to a full one


def _get(run, lead, key):
    # box snapped to the 0.01° grid, half a step wider so that rounding never drops an edge row
    lat, lon, half = round(score.LAT, 2), round(score.LON, 2), CROP // 2 * STEP
    edge = STEP / 2
    q = (f'service=WCS&version=2.0.1&format=image/tiff&coverageid={FIELD}___{run:%Y-%m-%dT%H.%M.00Z}_PT15M'
         f'&subset=time({lead})&subset=lat({lat - half - edge:.3f},{lat + half + edge:.3f})'
         f'&subset=long({lon - half - edge:.3f},{lon + half + edge:.3f})')
    # key through stdin: never visible in the process list
    out = subprocess.run(['curl', '-sf', '--retry', '2', '--max-time', '20', '-H', '@-', f'{WCS}?{q}'],
                         input=f'apikey: {key}'.encode(), capture_output=True, check=True).stdout
    return read_tiff(out)


def summary(a):
    """One quarter: a (CROP + 1)² array centred on the station pixel → station, 3×3 maximum, grid."""
    if a.shape != (CROP + 1, CROP + 1):
        raise ValueError(f'unexpected grid {a.shape}')
    c, n = CROP // 2, CROP // CELL
    grid = np.nan_to_num(a[:CROP, :CROP]).reshape(n, CELL, n, CELL).mean(axis=(1, 3))
    centre, near = float(a[c, c]), float(a[c - 1:c + 2, c - 1:c + 2].max())
    return {'station_mm': None if np.isnan(centre) else round(centre, 2),
            'max3_mm': None if np.isnan(near) else round(near, 2),
            'grille': base64.b64encode(np.round(grid * 100).clip(0, 65535).astype('<u2').tobytes()).decode()}


def latest(now, key):
    """Latest published run and its first quarter (published about 5 to 10 minutes after its time)."""
    run = now.astimezone(timezone.utc).replace(second=0, microsecond=0)
    run -= timedelta(minutes=run.minute % 5)
    for i in range(1, 7):
        try:
            return run - timedelta(minutes=5 * i), _get(run - timedelta(minutes=5 * i), LEADS[0], key)
        except subprocess.CalledProcessError:
            continue
    raise RuntimeError('no run in the last 30 minutes')


def record(now=None):
    """Journal block; never raises (the forecast must not depend on PIAF). None without a key."""
    key = os.environ.get('MF_API_KEY')
    if not key:
        return None
    try:
        run, first = latest(now or datetime.now(timezone.utc), key)
        with ThreadPoolExecutor(4) as ex:
            rest = list(ex.map(lambda s: _get(run, s, key), LEADS[1:]))
        return {'source': 'Météo-France PIAF', 'passage_utc': run.isoformat(timespec='minutes'), 'pas_min': 15,
                'cellule_px': CELL, 'taille': CROP // CELL, 'quarts': [summary(a) for a in [first, *rest]]}
    except Exception as e:
        print(f'  PIAF indisponible : {type(e).__name__}', flush=True)   # type only: no URL or key in public logs
        return None


if __name__ == '__main__':
    r = record()
    if r:
        print(r['passage_utc'], len(r['quarts']), 'quarts ; station (mm) :', [q['station_mm'] for q in r['quarts']],
              '; maximum de la grille :', max(np.frombuffer(base64.b64decode(q['grille']), '<u2').max() for q in r['quarts']) / 100)
