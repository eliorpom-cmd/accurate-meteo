"""Unit tests for the combined estimators saved in the frozen models. No network, no scikit-learn needed."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import numpy as np
    import modeles
except ImportError:
    np = None


class Constant:
    classes_ = [0, 1]

    def __init__(self, v):
        self.v = v

    def predict(self, X):
        return np.full(len(X), float(self.v))

    def predict_proba(self, X):
        return np.tile([1 - self.v, self.v], (len(X), 1))


@unittest.skipIf(np is None, 'numpy not installed')
class CombinedEstimatorsTest(unittest.TestCase):
    def test_mix_is_half_direct_half_corrected_mean(self):
        m = modeles.MixRegressor(Constant(10), [Constant(1), Constant(3)], [1, 2])
        # mean of the models 6, correction +2 → 8; with the direct forecast 10 → 9
        self.assertAlmostEqual(m.predict([[99, 4, 8]])[0], 9)

    def test_mix_ignores_missing_models(self):
        m = modeles.MixRegressor(Constant(10), [Constant(0)], [1, 2])
        self.assertAlmostEqual(m.predict([[99, float('nan'), 8]])[0], 9)

    def test_mix_without_any_model_is_the_direct_forecast(self):
        m = modeles.MixRegressor(Constant(10), [Constant(0)], [1, 2])
        self.assertAlmostEqual(m.predict([[99, float('nan'), float('nan')]])[0], 10)

    def test_soft_classifier_averages_probabilities(self):
        p = modeles.SoftClassifier([Constant(.2), Constant(.6)]).predict_proba([[0]])
        self.assertAlmostEqual(p[0][1], .4)


if __name__ == '__main__':
    unittest.main()
