import hashlib
import json
import uuid
from datetime import datetime, timezone


def create_evidence(method_id, method_version, dataset_id, dataset_version,
                    attribute_profile_version, source_sha256, input_column_ids,
                    analysis_unit, parameters, sample_count, computed_result,
                    execution_status="computed", verification_status="unverified",
                    applicable_scope=None, limitations=None, evidence_type=None,
                    analysis_track="label-assisted", physical_quantities=None,
                    target_column_names=None, target_column_ids=None, result_type=None):
    if evidence_type in (None, "", "analysis_result"):
        raise ValueError("Evidence type must be explicit")
    if execution_status not in {"computed", "stale", "failed", "not_applicable"}:
        raise ValueError("Unsupported evidence execution status")
    if analysis_track not in {"blind", "label-assisted"}:
        raise ValueError("Evidence analysis track must be blind or label-assisted")
    if not dataset_id or not source_sha256:
        raise ValueError("Dataset identity and source SHA-256 are required")
    if not target_column_ids:
        raise ValueError("Target column IDs are required")
    identity = {
        "method_id": method_id,
        "method_version": method_version,
        "dataset_id": dataset_id,
        "dataset_version": dataset_version,
        "attribute_profile_version": attribute_profile_version,
        "source_sha256": source_sha256,
        "input_column_ids": sorted(input_column_ids),
        "analysis_unit": analysis_unit,
        "parameters": parameters,
        "evidence_type": evidence_type,
        "analysis_track": analysis_track,
        "physical_quantities": sorted(physical_quantities or []),
        "target_column_names": sorted(target_column_names or []),
        "target_column_ids": sorted(target_column_ids or []),
        "result_type": result_type,
    }
    digest = hashlib.sha256(json.dumps(identity, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return {
        "evidence_id": "EV-" + digest[:16],
        "method_id": method_id,
        "method_version": method_version,
        "dataset_id": dataset_id,
        "dataset_version": dataset_version,
        "attribute_profile_version": attribute_profile_version,
        "source_sha256": source_sha256,
        "input_column_ids": sorted(input_column_ids),
        "analysis_unit": analysis_unit,
        "parameters": parameters,
        "sample_count": sample_count,
        "computed_result": computed_result,
        "execution_status": execution_status,
        "verification_status": verification_status,
        "applicable_scope": applicable_scope or "unknown",
        "limitations": limitations or [],
        "evidence_type": evidence_type or "analysis_result",
        "analysis_track": analysis_track,
        "physical_quantities": sorted(physical_quantities or []),
        "target_column_names": sorted(target_column_names or []),
        "target_column_ids": sorted(target_column_ids or []),
        "result_type": result_type or "computed",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "uuid": str(uuid.uuid4()),
    }


def stale_evidence(evidence, dataset_version=None, attribute_profile_version=None,
                  column_ids=None, parameters=None, method_version=None):
    stale_reasons = []
    if dataset_version is not None and evidence["dataset_version"] != dataset_version:
        stale_reasons.append("dataset_version")
    if attribute_profile_version is not None and evidence["attribute_profile_version"] != attribute_profile_version:
        stale_reasons.append("attribute_profile_version")
    if column_ids is not None and set(evidence["input_column_ids"]) != set(column_ids):
        stale_reasons.append("input_column_ids")
    if parameters is not None and evidence["parameters"] != parameters:
        stale_reasons.append("parameters")
    if method_version is not None and evidence["method_version"] != method_version:
        stale_reasons.append("method_version")
    if stale_reasons:
        stale = dict(evidence)
        stale["execution_status"] = "stale"
        stale["stale_reasons"] = stale_reasons
        stale["verification_status"] = "unverified"
        return stale
    return dict(evidence)
