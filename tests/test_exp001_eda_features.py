import unittest

import numpy as np
import pandas as pd

from core.evidence import create_evidence, stale_evidence
from core.decision import evaluate_method
from core.routing import build_routes
from data_engine.eda import (
    blind_track_review,
    effect_comparison,
    group_statistics,
    operating_area_analysis,
    relationship_analysis,
    univariate,
)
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
        evidence = create_evidence(
            "EDA-UNIVARIATE", "1", "D", 1, 0, "sha", ["col"], "rows", {}, 4, {},
            evidence_type="descriptive_statistics",
            target_column_ids=["cid"],
        )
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
        evidence_route = build_routes(
            [{"id": "EDA", "name": "General EDA", "requiredRules": [{"op": "is", "id": "numeric", "value": "YES"}]}],
            {"numeric": "YES", "related_columns": ["global"]},
            {"EDA": [{"evidence_id": "EV-2", "target_column_names": ["rpm"], "target_column_ids": ["rpm-id"]}]},
        )
        self.assertEqual(evidence_route[0]["target_columns"], ["rpm"])
        self.assertEqual(evidence_route[0]["target_column_ids"], ["rpm-id"])

    def test_effect_comparison_and_operating_area(self):
        frame = pd.DataFrame({
            "rpm": [1000, 1100, 1200, 1300, 1400, 1500],
            "torque": [50, 45, 40, 35, 30, 25],
            "state": ["normal", "normal", "normal", "failure", "failure", "failure"],
        })
        effect = effect_comparison(frame, "torque", "state")
        self.assertEqual(effect["groups"]["normal"]["count"], 3)
        self.assertEqual(effect["groups"]["failure"]["count"], 3)
        self.assertGreater(abs(effect["cohens_d_b_minus_a"]), 1.0)
        self.assertIsNone(effect["p_value"])

        area = operating_area_analysis(frame, "rpm", "torque", bins=3)
        self.assertEqual(area["status"], "computed")
        self.assertEqual(area["valid_count"], 6)
        self.assertTrue(area["occupied_bins"])

    def test_blind_track_review_rejects_label_features(self):
        frame = pd.DataFrame({"rpm": [1, 2], "Machine failure": [0, 1]})
        profile = {
            "columns": [
                {"column": "rpm", "role": "Numeric Signal"},
                {"column": "Machine failure", "role": "Target Label"},
            ],
            "feature_columns": ["rpm", "Machine failure"],
            "excluded_features": ["Machine failure"],
            "label_audit": {"distributions": [{"column": "Machine failure"}]},
        }
        result = blind_track_review(frame, profile)
        self.assertEqual(result["status"], "failed")
        self.assertIn("Machine failure", result["invalid_blind_features"])

    def test_audit_bridge_missing_checked_from_direct_audit(self):
        from core.audit_bridge import conditions
        profile = {
            "row_count": 10,
            "label_column": None,
            "timestamp_column": None,
            "gaps_exist": None,
            "segment_count": None,
            "stored_sampling_hz": None,
            "sampling_consistent": None,
            "median_segment_samples": None,
            "max_segment_samples": None,
            "signal_columns": ["x"],
            "columns": [{"missing_count": 0}, {"missing_count": 0}],
            "audit_config": {},
        }
        result = conditions(profile)
        self.assertEqual(result["missing_checked"], "YES")
        self.assertEqual(result["time_series"], "NO")

    def test_d07_allows_static_regime_but_not_unknown_timestamp(self):
        from core.registry_loader import load_registry
        methods = {item["id"]: item for item in load_registry()["methods"]}
        d07 = methods["D07"]
        static = evaluate_method(d07, {"numeric": "YES", "time_series": "NO", "controls": "UNKNOWN"})
        unknown = evaluate_method(d07, {"numeric": "YES", "time_series": "UNKNOWN", "controls": "UNKNOWN"})
        self.assertIn(static["decision_status"], {"RECOMMENDED", "CONDITIONAL"})
        self.assertEqual(unknown["decision_status"], "UNKNOWN")

    def test_compound_and_or_unknown_and_false(self):
        from core.decision import evaluate_rule_tri, evaluate_rule_trace
        and_rule = {"op": "and", "rules": [
            {"op": "is", "id": "a", "value": "YES"},
            {"op": "is", "id": "b", "value": "YES"},
        ]}
        or_rule = {"op": "or", "rules": [
            {"op": "is", "id": "a", "value": "YES"},
            {"op": "is", "id": "b", "value": "YES"},
        ]}
        self.assertEqual(evaluate_rule_tri(and_rule, {"a": "YES", "b": "UNKNOWN"})[0], "UNKNOWN")
        self.assertEqual(evaluate_rule_tri(and_rule, {"a": "YES", "b": "NO"})[0], "FALSE")
        self.assertEqual(evaluate_rule_tri(or_rule, {"a": "NO", "b": "UNKNOWN"})[0], "UNKNOWN")
        self.assertEqual(evaluate_rule_tri(or_rule, {"a": "YES", "b": "NO"})[0], "TRUE")
        mixed = evaluate_rule_trace(and_rule, {"a": "YES", "b": "UNKNOWN"})
        self.assertEqual(mixed["state"], "UNKNOWN")
        self.assertEqual(mixed["leaf_states"]["a"], "TRUE")
        self.assertEqual(mixed["leaf_states"]["b"], "UNKNOWN")

    def test_not_if_and_blocking_rule_states(self):
        from core.decision import evaluate_rule_tri, evaluate_method
        self.assertEqual(evaluate_rule_tri({"op": "not", "rule": {"op": "is", "id": "a", "value": "YES"}}, {"a": "YES"})[0], "FALSE")
        self.assertEqual(evaluate_rule_tri({"op": "not", "rule": {"op": "is", "id": "a", "value": "YES"}}, {"a": "UNKNOWN"})[0], "UNKNOWN")
        if_rule = {"op": "if",
                    "when": {"op": "is", "id": "mode", "value": "YES"},
                    "then": {"op": "is", "id": "a", "value": "YES"},
                    "else": {"op": "is", "id": "b", "value": "YES"}}
        self.assertEqual(evaluate_rule_tri(if_rule, {"mode": "UNKNOWN", "a": "UNKNOWN", "b": "NO"})[0], "UNKNOWN")
        method = {
            "id": "BLOCK-TEST",
            "requiredRules": [],
            "recommendedRules": [],
            "blockingRules": [{"op": "is", "id": "blocked", "value": "YES"}],
        }
        active = evaluate_method(method, {"blocked": "YES"})
        inactive = evaluate_method(method, {"blocked": "NO"})
        unknown = evaluate_method(method, {"blocked": "UNKNOWN"})
        self.assertEqual(active["decision_status"], "BLOCKED")
        self.assertEqual(inactive["decision_status"], "RECOMMENDED")
        self.assertEqual(unknown["decision_status"], "UNKNOWN")

    def test_method_aggregate_or_status(self):
        from core.decision import evaluate_method
        method = {
            "id": "OR-TEST",
            "requiredRules": [{
                "op": "or",
                "rules": [
                    {"op": "is", "id": "a", "value": "YES"},
                    {"op": "is", "id": "b", "value": "YES"},
                ],
            }],
        }
        true_false = evaluate_method(method, {"a": "YES", "b": "NO"})
        true_unknown = evaluate_method(method, {"a": "YES", "b": "UNKNOWN"})
        false_false = evaluate_method(method, {"a": "NO", "b": "NO"})
        false_unknown = evaluate_method(method, {"a": "NO", "b": "UNKNOWN"})
        self.assertEqual(true_false["decision_status"], "RECOMMENDED")
        self.assertEqual(true_unknown["decision_status"], "RECOMMENDED")
        self.assertEqual(false_false["decision_status"], "BLOCKED")
        self.assertEqual(false_unknown["decision_status"], "UNKNOWN")
        self.assertNotIn("b", true_false["failed_conditions"] if true_false["failed_conditions"] else [])

    def test_method_aggregate_and_not_if_status(self):
        from core.decision import evaluate_method
        and_method = {
            "id": "AND-TEST",
            "requiredRules": [{"op": "and", "rules": [
                {"op": "is", "id": "a", "value": "YES"},
                {"op": "is", "id": "b", "value": "YES"},
            ]}],
        }
        self.assertEqual(evaluate_method(and_method, {"a": "YES", "b": "UNKNOWN"})["decision_status"], "UNKNOWN")
        self.assertEqual(evaluate_method(and_method, {"a": "YES", "b": "NO"})["decision_status"], "BLOCKED")
        not_method = {
            "id": "NOT-TEST",
            "requiredRules": [{"op": "not", "rule": {"op": "is", "id": "a", "value": "YES"}}],
        }
        self.assertEqual(evaluate_method(not_method, {"a": "NO"})["decision_status"], "RECOMMENDED")
        self.assertEqual(evaluate_method(not_method, {"a": "YES"})["decision_status"], "BLOCKED")
        if_method = {
            "id": "IF-TEST",
            "requiredRules": [{"op": "if",
                               "when": {"op": "is", "id": "mode", "value": "YES"},
                               "then": {"op": "is", "id": "a", "value": "YES"},
                               "else": {"op": "is", "id": "b", "value": "YES"}}],
        }
        self.assertEqual(evaluate_method(if_method, {"mode": "UNKNOWN", "a": "NO", "b": "NO"})["decision_status"], "BLOCKED")
        self.assertEqual(evaluate_method(if_method, {"mode": "UNKNOWN", "a": "UNKNOWN", "b": "NO"})["decision_status"], "UNKNOWN")

    def test_aggregate_blocking_rule_status(self):
        from core.decision import evaluate_method
        method = {
            "id": "BLOCK-OR",
            "requiredRules": [],
            "blockingRules": [{"op": "or", "rules": [
                {"op": "is", "id": "x", "value": "YES"},
                {"op": "is", "id": "y", "value": "YES"},
            ]}],
        }
        self.assertEqual(evaluate_method(method, {"x": "YES", "y": "NO"})["decision_status"], "BLOCKED")
        self.assertEqual(evaluate_method(method, {"x": "NO", "y": "NO"})["decision_status"], "RECOMMENDED")
        self.assertEqual(evaluate_method(method, {"x": "NO", "y": "UNKNOWN"})["decision_status"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
