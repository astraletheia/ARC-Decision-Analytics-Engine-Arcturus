import unittest

from knowledge.expert_system import (
    assess_sampling,
    evaluate_modal_analysis,
    get_expert_module,
    rotating_frequency_markers,
)


class ExpertSystemTests(unittest.TestCase):
    def test_rotating_module_preserves_fault_catalog(self):
        module = get_expert_module("rotating_fault_diagnosis")
        faults = {fault["id"]: fault for fault in module["faults"]}
        self.assertEqual(len(faults), 25)
        self.assertIn("unbalance", faults)
        self.assertIn("bearing_defect", faults)
        self.assertEqual(faults["unbalance"]["signature"]["ratios"], ["1X"])

    def test_modal_module_evaluates_unknown_and_failed_states(self):
        results = evaluate_modal_analysis({})
        self.assertEqual(results["FEM"]["status"], "추가 확인 필요")
        states = {
            item["id"]: "yes"
            for group in get_expert_module("modal_analysis_checklist")["groups"]
            for item in group["items"]
        }
        states["boundary"] = "no"
        results = evaluate_modal_analysis(states)
        self.assertEqual(results["FEM"]["status"], "조건 미충족")

    def test_sampling_assessment_boundaries(self):
        self.assertEqual(assess_sampling(100, 200)["status"], "이론적 조건 미충족")
        self.assertEqual(assess_sampling(100, 500)["status"], "실무 초기 권장 배율 충족")
        with self.assertRaises(ValueError):
            assess_sampling(0, 100)

    def test_broken_rotor_sideband_marker(self):
        markers = rotating_frequency_markers(
            rpm=1740,
            line_frequency=60,
            poles=4,
        )
        self.assertGreater(markers["rotor_sideband_hz"], 0)
        self.assertAlmostEqual(markers["shaft_hz"], 29)


if __name__ == "__main__":
    unittest.main()
