import copy
import unittest

from core.intelligence_core import (
    blind_analysis_context,
    compare_reference_metrics,
    discover_methods,
    match_evidence_to_methods,
)
from core.registry_loader import load_registry


class IntelligenceCoreTests(unittest.TestCase):
    def test_discovery_does_not_require_manual_method_ids(self):
        result = discover_methods(
            conditions={
                "numeric": "YES",
                "time_series": "NO",
                "missing_checked": "YES",
            },
            goal="explore",
            data_structure="tabular",
        )
        ids = {item["method_id"] for item in result["candidates"]}
        self.assertIn("D06", ids)
        self.assertIn("D07", ids)
        self.assertEqual(result["registry_method_count"], 180)

    def test_evidence_matching_without_manual_method_connection(self):
        evidence = [{
            "evidence_id": "EV-REL",
            "method_id": "EDA-RELATIONSHIP",
            "evidence_type": "relationship",
            "physical_quantities": ["rotational_speed", "torque"],
            "analysis_track": "blind",
            "execution_status": "computed",
            "verification_status": "unverified",
        }]
        result = match_evidence_to_methods(evidence, analysis_track="blind")
        ids = {item["method_id"] for item in result["matches"]}
        self.assertIn("D07", ids)
        self.assertTrue(all(item["supporting_evidence"] for item in result["matches"]))

    def test_blind_context_removes_label_information(self):
        profile = {
            "label_audit": {"distributions": [{"column": "Machine failure"}]},
            "excluded_features": ["TWF", "HDF"],
        }
        evidence = [
            {"evidence_id": "EV-B", "analysis_track": "blind", "target_column_names": ["rpm"]},
            {"evidence_id": "EV-A", "analysis_track": "label-assisted", "target_column_names": ["Machine failure"]},
        ]
        context = blind_analysis_context(profile, evidence, {
            "label_trusted": "YES",
            "normal_rows": 9661,
            "abnormal_rows": 339,
            "labels": "YES",
            "numeric": "YES",
        })
        self.assertEqual([item["evidence_id"] for item in context["evidence"]], ["EV-B"])
        self.assertNotIn("label_trusted", context["conditions"])
        self.assertNotIn("normal_rows", context["conditions"])

    def test_reference_comparison_pass_and_fail(self):
        passed = compare_reference_metrics(
            {"pearson": 0.876107},
            {"pearson": 0.876108},
            {"pearson": {"absolute": 0.000002, "relative": 0.00001}},
            "sha", "sha",
        )
        self.assertEqual(passed["status"], "PASS")
        failed = compare_reference_metrics(
            {"pearson": 0.8},
            {"pearson": 1.0},
            {"pearson": {"absolute": 0.01, "relative": 0.01}},
            "sha-a", "sha-b",
        )
        self.assertEqual(failed["status"], "FAIL")
        self.assertIn("pearson", failed["failed_metrics"])
        self.assertIn("source_sha256", failed["failed_metrics"])

    def test_unknown_is_not_applicable_or_passed(self):
        registry = load_registry()
        result = discover_methods(
            conditions={"numeric": "YES", "time_series": "UNKNOWN"},
            goal="modal",
        )
        modal = [item for item in result["candidates"] if item["method_id"] in {"V06", "V04"}]
        self.assertTrue(modal)
        for item in modal:
            self.assertIn(item["discovery_status"], {"UNKNOWN", "BLOCKED", "NOT_APPLICABLE"})

    def test_blind_routing_excludes_changed_label_evidence(self):
        profile = {
            "label_audit": {"distributions": [{"column": "Machine failure"}]},
            "excluded_features": ["TWF", "HDF"],
        }
        evidence_a = [{
            "evidence_id": "EV-B1",
            "analysis_track": "blind",
            "evidence_type": "relationship",
            "target_column_names": ["rpm", "torque"],
            "execution_status": "computed",
        }]
        evidence_b = [{
            "evidence_id": "EV-B2",
            "analysis_track": "blind",
            "evidence_type": "relationship",
            "target_column_names": ["rpm", "torque"],
            "execution_status": "computed",
        }]
        context_a = blind_analysis_context(profile, evidence_a, {"numeric": "YES"})
        context_b = blind_analysis_context(profile, evidence_b, {"numeric": "YES"})
        self.assertEqual(context_a["evidence"][0]["target_column_names"],
                         context_b["evidence"][0]["target_column_names"])


if __name__ == "__main__":
    unittest.main()
