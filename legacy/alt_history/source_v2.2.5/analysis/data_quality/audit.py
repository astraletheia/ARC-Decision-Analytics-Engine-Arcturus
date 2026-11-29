"""Compatibility imports. Canonical implementation: data_engine.audit/loader."""
from data_engine.audit import audit,infer_roles,dt_histogram
from data_engine.loader import read_csv
from data_engine.schema import ROLES,DATASET_ROLES
from core.serialization import safe_json
__all__=['audit','infer_roles','dt_histogram','read_csv','safe_json','ROLES','DATASET_ROLES']
