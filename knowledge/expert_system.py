import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES_FILE = ROOT / "expert_modules.json"


def load_expert_modules():
    with MODULES_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def get_expert_module(module_id):
    for module in load_expert_modules()["modules"]:
        if module["id"] == module_id:
            return module
    raise KeyError(module_id)


def evaluate_modal_analysis(states):
    module = get_expert_module("modal_analysis_checklist")
    conditions = {
        item["id"]: item
        for group in module["groups"]
        for item in group["items"]
    }
    normalized = {}
    for key in conditions:
        normalized[key] = states.get(key, "unknown")
        if normalized[key] not in ("yes", "no", "unknown"):
            normalized[key] = "unknown"

    results = {}
    for method_id, method in module["methods"].items():
        passed = [key for key in method["requirements"] if normalized[key] == "yes"]
        failed = [key for key in method["requirements"] if normalized[key] == "no"]
        unknown = [key for key in method["requirements"] if normalized[key] == "unknown"]
        total = len(method["requirements"])
        if failed:
            status = "조건 미충족"
        elif unknown:
            status = "추가 확인 필요"
        else:
            status = "기본 조건 충족"
        results[method_id] = {
            "name": method["name"],
            "status": status,
            "ratio": len(passed) / total,
            "passed": passed,
            "failed": failed,
            "unknown": unknown,
        }
    return results


def assess_sampling(fmax_hz, fs_hz):
    if not isinstance(fmax_hz, (int, float)) or not isinstance(fs_hz, (int, float)):
        raise ValueError("주파수는 숫자여야 합니다.")
    if fmax_hz <= 0 or fs_hz <= 0:
        raise ValueError("양수의 주파수를 입력하세요.")
    ratio = fs_hz / fmax_hz
    if ratio <= 2:
        status = "이론적 조건 미충족"
    elif ratio < 5:
        status = "이론적 조건 충족 / 추가 검토 필요"
    else:
        status = "실무 초기 권장 배율 충족"
    return {
        "nyquist_hz": fs_hz / 2,
        "ratio": ratio,
        "status": status,
    }


def rotating_frequency_markers(rpm, teeth=None, blades=None, ball_count=None,
                               ball_diameter=None, bearing_diameter=None,
                               contact_angle_deg=None, line_frequency=None,
                               poles=None):
    rpm_hz = rpm / 60
    markers = {"shaft_hz": rpm_hz}
    if teeth:
        markers["gmf_hz"] = teeth * rpm_hz
    if blades:
        markers["bpf_hz"] = blades * rpm_hz
    if all(value is not None for value in (ball_count, ball_diameter, bearing_diameter, contact_angle_deg)):
        import math
        if bearing_diameter > 0 and ball_diameter > 0:
            q = ball_diameter / bearing_diameter * math.cos(math.radians(contact_angle_deg))
            markers["bpfo_hz"] = ball_count * rpm_hz / 2 * (1 - q)
            markers["bpfi_hz"] = ball_count * rpm_hz / 2 * (1 + q)
            markers["bsf_hz"] = rpm_hz * bearing_diameter / (2 * ball_diameter) * (1 - q * q)
            markers["ftf_hz"] = rpm_hz / 2 * (1 - q)
    if all(value is not None for value in (rpm, line_frequency, poles)):
        synchronous_rpm = 120 * line_frequency / poles
        slip = (synchronous_rpm - rpm) / synchronous_rpm
        if 0 < slip < 1:
            markers["rotor_sideband_hz"] = 2 * slip * line_frequency
            markers["slip"] = slip
    return markers
