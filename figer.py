"""Train and freeze the production models (see modeles.py), and measure each one honestly first.

Honest check: train on everything before 2025-10-01, test on 2025-10-01 → end, compare with the best weather
model alone on the same cases. Then retrain on the whole period and save to modeles/*.joblib.

Usage: OMP_NUM_THREADS=4 nice -n 10 .venv/bin/python figer.py [model names]   (cache only, writes FIGE.md)
"""
import os
import sys
from datetime import date, timedelta
import joblib
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
import blend
import modeles
import score

OUT = score.MODELES
ONLY = set(sys.argv[1:])  # names of the models to retrain (none given: all of them)
SPLIT = score.TEST_FROM
# Recent months weigh more only where it helped (recency.py: J+1 half-days +0.9 point with 12 months;
# no gain hourly nor at J+3)
BLOCK_HALF_LIFE = {1: 12}
REPORT = ['# Modèles figés\n',
          f'Test honnête : entraîné avant le {SPLIT}, noté du {SPLIT} au {score.END}, '
          'comparé au meilleur modèle météo seul sur les mêmes cas. Puis réentraîné sur toute la période.\n',
          '| Modèle figé | Mesure | Figé | Meilleur modèle seul | Cas testés |', '|---|---|---|---|---|']


def day(k):
    return k[0] if isinstance(k, tuple) else k.date()


PROD = dict(max_iter=300, learning_rate=0.05, max_leaf_nodes=15, l2_regularization=1.0)
# Gentler settings: less trust in details of the past, for uncertain ranges and for small corrections
SOFT = dict(max_iter=150, learning_rate=0.04, max_leaf_nodes=6, l2_regularization=10.0, min_samples_leaf=40,
            max_features=0.3)
SEEDS = 2
# December 2026 trials (months never seen in training, then the live days): 'soft' for the sky at J+3..J+7,
# 'mix' for temperature. Everything else keeps the first recipe.
RECIPES = {**{f'bloc{d}_condition': 'soft' for d in range(3, 8)},
           **{f'bloc{d}_temperature': 'mix' for d in range(1, 8)}, 'heure_temperature': 'mix', 'heure_loin_temperature': 'mix'}


def fit(kind, X, y, w=None, recipe=None):
    keep = [j for j in range(X.shape[1]) if len(np.unique(X[:, j][~np.isnan(X[:, j])])) >= 2]
    K = X[:, keep]
    if recipe == 'soft':
        return modeles.SoftClassifier([HistGradientBoostingClassifier(random_state=s, **SOFT).fit(K, y, sample_weight=w)
                                       for s in range(SEEDS)]), keep
    cls = HistGradientBoostingClassifier if kind == 'cls' else HistGradientBoostingRegressor
    est = cls(random_state=0, **PROD).fit(K, y, sample_weight=w)
    if recipe == 'mix':
        j = 3 + modeles.FEATS.index('temperature')   # 3 calendar columns first (modeles.row)
        mix = modeles.MixRegressor(est, [], [i for i, c in enumerate(keep) if c >= 3 and (c - j) % len(modeles.FEATS) == 0])
        gap = y - mix.mean(K)
        ok = ~np.isnan(gap)
        mix.residuals = [HistGradientBoostingRegressor(random_state=s, **SOFT).fit(
            K[ok], gap[ok], sample_weight=None if w is None else w[ok]) for s in range(SEEDS)]
        est = mix
    return est, keep


def predict_condition(est, keep, X):
    p = np.zeros((len(X), 4))
    p[:, est.classes_] = est.predict_proba(X[:, keep])
    return np.argmax(p @ blend.C.T, axis=1)


def csi(pred, y):
    hit, miss, fa = np.sum(pred & y), np.sum(~pred & y), np.sum(pred & ~y)
    return 100 * hit / max(1, hit + miss + fa)


def recency(keys, until, half_life):
    """Weight 0.5 ** (age in months / half-life), age counted back from `until` (None → equal weights)."""
    if half_life is None:
        return None
    age = np.array([(until - day(k)).days / 30.4 for k in keys])
    return 0.5 ** (np.clip(age, 0, None) / half_life)


def freeze(name, kind, keys, X, y, singles, models, extra=None, half_life=None):
    """singles: {model: forecast value per key (None if missing)} for the baseline."""
    if ONLY and name not in ONLY:
        return
    recipe = RECIPES.get(name)
    test = np.array([day(k) >= SPLIT for k in keys])
    tr_keys = [k for k, t in zip(keys, test) if not t]
    est, keep = fit('cls' if kind in ('condition', 'pluie') else 'reg', X[~test], y[~test],
                    recency(tr_keys, SPLIT, half_life), recipe)
    if kind == 'condition':
        got = blend.summary(predict_condition(est, keep, X[test]), y[test])[0]
        measure, fmt, better = 'condition /100', '{:.1f}', max
    elif kind == 'pluie':
        thr = extra or 0.5
        got = csi(est.predict_proba(X[test][:, keep])[:, 1] >= thr, y[test].astype(bool))
        measure, fmt, better = 'réussite pluie %', '{:.1f}', max
    else:
        got = np.mean(np.abs(est.predict(X[test][:, keep]) - y[test]))
        measure, fmt, better = 'erreur moyenne', '{:.2f}', min
    base = {}
    for m, vals in singles.items():
        v = [vals[i] for i in np.where(test)[0]]
        ok = [i for i, x in enumerate(v) if x is not None]
        if len(ok) < 0.9 * len(v):
            continue
        yt = y[test][ok]
        if kind == 'condition':
            base[m] = blend.summary([v[i] for i in ok], yt)[0]
        elif kind == 'pluie':
            base[m] = csi(np.array([v[i] for i in ok]), yt.astype(bool))
        else:
            base[m] = np.mean(np.abs(np.array([v[i] for i in ok]) - yt))
    bm = better(base, key=base.get) if base else None
    REPORT.append(f'| {name} | {measure} | **{fmt.format(got)}** | '
                  + (f'{fmt.format(base[bm])} ({bm})' if bm else '-') + f' | {test.sum()} |')
    print(REPORT[-1], flush=True)
    est, keep = fit('cls' if kind in ('condition', 'pluie') else 'reg', X, y,
                    recency(keys, max(day(k) for k in keys), half_life), recipe)
    joblib.dump({'est': est, 'keep': keep, 'models': models, 'kind': kind, 'threshold': extra,
                 'half_life': half_life, 'recipe': recipe},
                os.path.join(OUT, f'{name}.joblib'), compress=3)


def build(fcs, obs, models, target, valid):
    keys = [k for k in sorted(obs) if valid(obs[k], k)
            and sum(fcs[m].get(k, {}).get('pluie_mm') is not None for m in models) >= len(models) // 2]
    X = np.array([modeles.row(k, fcs, models) for k in keys])
    y = np.array([target(obs[k]) for k in keys])
    return keys, X, y


def report():
    """Write FIGE.md; after a partial run, replace only the rows of the retrained models."""
    path = os.path.join(score.SORTIE, 'FIGE.md')
    lines = REPORT
    if ONLY and os.path.exists(path):
        new = {r.split('|')[1].strip(): r for r in REPORT[4:]}
        old = open(path).read().split('\n')
        lines = [new.pop(r.split('|')[1].strip(), r) if r.startswith('| ') else r for r in old]
        last = max(i for i, r in enumerate(lines) if r.startswith('|'))
        lines[last + 1:last + 1] = new.values()   # models added since the last full run
        note = f'Réentraînés seuls, avec les mesures jusqu\'au {score.END} (test honnête jusqu\'à cette date) : '
        while lines and not lines[-1]:
            lines.pop()
        lines += ['', note + ', '.join(r.split('|')[1].strip() for r in REPORT[4:]) + '.']
    open(path, 'w').write('\n'.join(lines) + '\n')


def main():
    os.makedirs(OUT, exist_ok=True)
    obs = score.load_obs()

    # ---------- hourly, the day before ----------
    hv = ','.join(f'{v}_previous_day1' for v in score.VARS)
    models = score.HOURLY_MODELS
    fcs = {m: modeles.hours(score.api(score.PREVIOUS, {'hourly': hv, 'models': m})['hourly'], '_previous_day1')
           for m in models}
    single = lambda keys, v: {m: [fcs[m].get(k, {}).get(v) for k in keys] for m in models}
    keys, X, y = build(fcs, obs, models, lambda o: o['cat'], lambda o, k: o['cat'] is not None)
    freeze('heure_condition', 'condition', keys, X, y, single(keys, 'cat'), models)
    keys, X, y = build(fcs, obs, models, lambda o: o['pluie_mm'] >= score.RAIN_HOUR, lambda o, k: o['pluie_mm'] is not None)
    rain_single = {m: [None if v is None else v >= score.RAIN_HOUR for v in vals]
                   for m, vals in single(keys, 'pluie_mm').items()}
    freeze('heure_pluie', 'pluie', keys, X, y.astype(int), rain_single, models, extra=0.5)
    for v in ('temperature', 'vent', 'rafales'):
        keys, X, y = build(fcs, obs, models, lambda o, v=v: o[v], lambda o, k, v=v: o.get(v) is not None)
        freeze(f'heure_{v}', 'reg', keys, X, y, single(keys, v), models)

    # ---------- half-days, 1 to 7 days ahead ----------
    oblocks = score.to_blocks(obs)
    hv = ','.join(f'{v}_previous_day{d}' for d in range(1, 8) for v in score.VARS)
    models = score.TREND_MODELS
    raw = {m: score.api(score.PREVIOUS, {'hourly': hv, 'models': m}) for m in models}
    for lead in range(1, 8):
        fcs = {m: modeles.blocks(modeles.hours(d['hourly'], f'_previous_day{lead}')) for m, d in raw.items()}
        single = lambda keys, v: {m: [fcs[m].get(k, {}).get(v) for k in keys] for m in models}
        keys, X, y = build(fcs, oblocks, models, lambda o: o['cat'], lambda o, k: o['cat'] is not None)
        freeze(f'bloc{lead}_condition', 'condition', keys, X, y, single(keys, 'cat'), models,
               half_life=BLOCK_HALF_LIFE.get(lead))
        for v in ('temperature', 'rafales'):
            keys, X, y = build(fcs, oblocks, models, lambda o, v=v: o[v], lambda o, k, v=v: o.get(v) is not None)
            freeze(f'bloc{lead}_{v}', 'reg', keys, X, y, single(keys, v), models,
                   half_life=None if v == 'temperature' else BLOCK_HALF_LIFE.get(lead))

    # ---------- hourly temperature 2 to 7 days ahead, all leads together ----------
    # One hour in two, alternating with the lead: neighbouring hours say almost the same thing
    if not ONLY or 'heure_loin_temperature' in ONLY:
        keys, X, y, single = [], [], [], {m: [] for m in models}
        for lead in range(2, 8):
            fcs = {m: modeles.hours(d['hourly'], f'_previous_day{lead}') for m, d in raw.items()}
            for k in sorted(obs):
                vals = {m: fcs[m].get(k, {}).get('temperature') for m in models}
                if (k.hour + lead) % 2 or obs[k].get('temperature') is None or sum(v is not None for v in vals.values()) < 3:
                    continue
                keys.append(k); X.append(modeles.row(k, fcs, models)); y.append(obs[k]['temperature'])
                for m in models:
                    single[m].append(vals[m])
        freeze('heure_loin_temperature', 'reg', keys, np.array(X), np.array(y), single, models)

    if ONLY and 'pluie2h' not in ONLY:
        return report()

    # ---------- rain in the next 2 hours, 20-minute slots ----------
    models = score.NOWCAST_MODELS
    oslots = score.to_slots(score.load_6min_rain(), 6)
    mslots, hctx = {}, {}
    for m in models:
        mslots[m] = modeles.slots(score.api(score.HISTORICAL, {'minutely_15': 'precipitation', 'models': m})['minutely_15'])
        hctx[m] = modeles.hourly_ctx(score.api(score.HISTORICAL, {'hourly': ','.join(score.VARS), 'models': m})['hourly'])
    keys = sorted(s for s in oslots if s in mslots['meteofrance_arome_france'])
    X = np.array([modeles.rain_row(s, mslots, hctx, models) for s in keys])
    y = np.array([oslots[s] >= score.RAIN_SLOT for s in keys]).astype(int)
    single = {m: [None if s not in mslots[m] else mslots[m][s] >= score.RAIN_SLOT for s in keys] for m in models}
    freeze('pluie2h', 'pluie', keys, X, y, single, models, extra=modeles.RAIN_2H_THRESHOLD)

    report()


if __name__ == '__main__':
    main()
