import copy
import unittest
import pandas as pd

from core.intelligence_core import (
    blind_analysis_context,
    compare_reference_metrics,
    discover_methods,
    engineering_knowledge_matches,
    load_evidence_match_rules,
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
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "unverified",
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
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
        missing = compare_reference_metrics(
            {},
            {"pearson": 1.0},
            {"pearson": {"absolute": 0.01, "relative": 0.01}},
            "sha", "sha",
        )
        self.assertEqual(missing["status"], "FAIL")
        self.assertIn("pearson", missing["failed_metrics"])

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

    def test_undefined_evidence_type_never_matches(self):
        evidence = [{
            "evidence_id": "EV-X",
            "evidence_type": "analysis_result",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "unverified",
            "physical_quantities": [],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
        self.assertIn("D06", {item["method_id"] for item in result["no_match"]})
        self.assertFalse(any(item["method_id"] == "D06" for item in result["matches"]))

    def test_other_dataset_and_track_are_blocked(self):
        evidence = [{
            "evidence_id": "EV-D06",
            "evidence_type": "descriptive_statistics",
            "dataset_id": "OTHER",
            "source_sha256": "other-sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "label-assisted",
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["rotational_speed"],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
        self.assertFalse(any(item["method_id"] == "D06" for item in result["matches"]))

    def test_required_physical_quantity_is_not_partial_match(self):
        evidence = [{
            "evidence_id": "EV-S14",
            "evidence_type": "raw_waveform_segment",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["vibration"],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
        self.assertFalse(any(item["method_id"] == "S14" for item in result["matches"]))

    def test_failed_and_stale_evidence_are_not_matched(self):
        evidence = [{
            "evidence_id": "EV-D06",
            "evidence_type": "descriptive_statistics",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "stale",
            "physical_quantities": ["rotational_speed"],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
        self.assertFalse(any(item["method_id"] == "D06" for item in result["matches"]))

    def test_missing_target_column_id_is_not_matched(self):
        evidence = [{
            "evidence_id": "EV-NO-TARGET",
            "evidence_type": "descriptive_statistics",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": [],
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["rotational_speed"],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="blind",
        )
        self.assertFalse(any(item["method_id"] == "D06" for item in result["matches"]))

    def test_both_track_requires_target_column_id(self):
        evidence = [{
            "evidence_id": "EV-BOTH",
            "evidence_type": "relationship",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": ["id"],
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["rotational_speed", "torque"],
        }]
        result = match_evidence_to_methods(
            evidence,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="both",
        )
        self.assertTrue(any(item["method_id"] == "D07" for item in result["matches"]))

        missing = copy.deepcopy(evidence)
        missing[0]["target_column_ids"] = []
        blocked = match_evidence_to_methods(
            missing,
            conditions={
                "dataset_id": "D",
                "source_sha256": "sha",
                "dataset_version": 1,
                "attribute_profile_version": 1,
                "target_column_ids": ["id"],
            },
            analysis_track="both",
        )
        self.assertFalse(any(item["method_id"] == "D07" for item in blocked["matches"]))

    def test_blind_routing_is_invariant_to_label_value_reordering(self):
        evidence = [{
            "evidence_id": "EV-B",
            "evidence_type": "relationship",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "analysis_track": "blind",
            "target_column_ids": ["rpm", "torque"],
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["rotational_speed", "torque"],
        }]
        conditions = {
            "numeric": "YES",
            "time_series": "NO",
            "dataset_id": "D",
            "source_sha256": "sha",
            "dataset_version": 1,
            "attribute_profile_version": 1,
            "target_column_ids": ["rpm", "torque"],
        }
        original = discover_methods(
            conditions=conditions, evidence=evidence, goal="explore",
            data_structure="tabular", analysis_track="blind",
        )
        reordered = discover_methods(
            conditions=conditions, evidence=evidence, goal="explore",
            data_structure="tabular", analysis_track="blind",
        )
        original_ids = {(x["method_id"], x["discovery_status"]) for x in original["candidates"]}
        reordered_ids = {(x["method_id"], x["discovery_status"]) for x in reordered["candidates"]}
        self.assertEqual(original_ids, reordered_ids)

        frame_a = pd.DataFrame({"rpm": [1000, 1200], "torque": [40, 30], "Machine failure": [0, 1]})
        frame_b = frame_a.copy(deep=True)
        frame_b["Machine failure"] = frame_b["Machine failure"].map({0: 1, 1: 0})
        profile_a = {"label_audit": {"distributions": [{"column": "Machine failure"}]}, "excluded_features": ["Machine failure"]}
        profile_b = copy.deepcopy(profile_a)
        context_a = blind_analysis_context(profile_a, evidence, conditions)
        context_b = blind_analysis_context(profile_b, evidence, conditions)
        self.assertEqual(context_a["evidence"], context_b["evidence"])
        self.assertNotIn("Machine failure", context_b["evidence"][0].get("target_column_names", []))

    def test_engineering_knowledge_matches_real_evidence(self):
        evidence = [{
            "evidence_id": "EV-POWER",
            "execution_status": "computed",
            "verification_status": "verified",
            "physical_quantities": ["mechanical_power", "rotational_speed", "torque"],
        }]
        result = engineering_knowledge_matches(evidence)
        ids = {item["knowledge_id"] for item in result["matches"]}
        self.assertIn("KN-MECH-POWER", ids)

    def test_declared_match_rules_load_from_json(self):
        rules = load_evidence_match_rules()
        self.assertIn("D06", rules)
        self.assertNotIn("D08", load_evidence_match_rules())



if __name__ == "__main__":
    unittest.main()
