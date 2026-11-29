import unittest

import numpy as np
import pandas as pd

from core.evidence import create_evidence, stale_evidence
from core.decision import evaluate_method
from core.routing import build_routes
from data_engine.eda import group_statistics, relationship_analysis, univariate
from engineering.features import mechanical_power, shaft_frequency, temperature_difference


class EXP001EDAAndFeatures(unittest.TestCase):
    def test_univariate_synthetic_statistics(self):
        result = univariate(pd.DataFrame({"x": [1.0, 2.0, 3.0, 4.0, 5.0]}), ["x"])
        item = result["variables"]["x"]
        self.assertAlmostEqual(item["mean"], 3.0)
        self.assertAlmostEqual(item["median"], 3.0)
        self.assertAlmostEqual(item["std_sample"], np.std([1, 2, 3, 4, 5], ddof=1))
        self.assertAlmostEqual(item["q1"], 2.0)
        self.assertAlmostEqual(item["q3"], 4.0)
        self.assertEqual(item["iqr"], 2.0)

    def test_relationship_pairwise_exact_result(self):
        frame = pd.DataFrame({"x": [1, 2, 3, 4], "y": [2, 4, 6, 8]})
        result = relationship_analysis(frame, ["x", "y"])
        pair = result["pairs"][0]
        self.assertEqual(pair["valid_count"], 4)
        self.assertAlmostEqual(pair["pearson"], 1.0)
        self.assertAlmostEqual(pair["spearman"], 1.0)

    def test_group_statistics(self):
        frame = pd.DataFrame({"group": ["A", "A", "B", "B"], "x": [1, 3, 10, 14]})
        result = group_statistics(frame, "x", "group")
        self.assertEqual(result["groups"]["A"]["count"], 2)
        self.assertAlmostEqual(result["groups"]["B"]["mean"], 12.0)

    def test_physical_feature_synthetic_calculations(self):
        power = mechanical_power([60, 120], [10, 5])
        np.testing.assert_allclose(power.to_numpy(), [62.83185307, 62.83185307], rtol=1e-9)
        delta = temperature_difference([313.15, 300.0], [290.15, 295.0], "K", "K")
        np.testing.assert_allclose(delta.to_numpy(), [23.0, 5.0], rtol=1e-12)
        frequency = shaft_frequency([60, 120])
        np.testing.assert_allclose(frequency.to_numpy(), [1.0, 2.0], rtol=1e-12)

    def test_temperature_unit_conversion(self):
        delta = temperature_difference([40.0], [32.0], "degC", "degF")
        self.assertAlmostEqual(float(delta.iloc[0]), 40.0)

    def test_feature_negative_and_evidence_stale(self):
        with self.assertRaises(ValueError):
            mechanical_power([60], [10], rpm_unit="K")
        evidence = create_evidence("EDA-UNIVARIATE", "1", "D", 1, 0, "sha", ["col"], "rows", {}, 4, {})
        stale = stale_evidence(evidence, dataset_version=2)
        self.assertEqual(stale["execution_status"], "stale")
        self.assertIn("dataset_version", stale["stale_reasons"])

    def test_decision_does_not_treat_unknown_as_passed(self):
        method = {
            "id": "TEST-FFT",
            "name": "FFT",
            "requiredRules": [{"op": "is", "id": "raw_waveform", "value": "YES"}],
            "recommendedRules": [],
            "blockingRules": [],
        }
        unknown = evaluate_method(method, {"raw_waveform": "UNKNOWN"})
        blocked = evaluate_method(method, {"raw_waveform": "NO"})
        passed = evaluate_method(method, {"raw_waveform": "YES"})
        self.assertEqual(unknown["decision_status"], "UNKNOWN")
        self.assertEqual(blocked["decision_status"], "BLOCKED")
        self.assertEqual(passed["decision_status"], "RECOMMENDED")

    def test_routing_preserves_evidence_and_priority(self):
        methods = [
            {"id": "FFT", "name": "FFT", "requiredRules": [{"op": "is", "id": "raw_waveform", "value": "YES"}]},
            {"id": "EDA", "name": "General EDA", "requiredRules": [{"op": "is", "id": "numeric", "value": "YES"}]},
        ]
        routes = build_routes(
            methods,
            {"raw_waveform": "UNKNOWN", "numeric": "YES", "goal": "explore", "related_columns": ["x"]},
            {"EDA": ["EV-1"]},
        )
        self.assertEqual(routes[0]["method_id"], "EDA")
        self.assertEqual(routes[0]["supporting_evidence"], ["EV-1"])


if __name__ == "__main__":
    unittest.main()
