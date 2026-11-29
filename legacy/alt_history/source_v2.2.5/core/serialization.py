"""Shared JSON-safe serialization; no UI or dataset lifecycle."""
import json
import numpy as np

def safe_json(value):
    def clean(v):
        if isinstance(v,dict): return {str(k):clean(x) for k,x in v.items()}
        if isinstance(v,(list,tuple)): return [clean(x) for x in v]
        if isinstance(v,(float,np.floating)): return float(v) if np.isfinite(v) else None
        if isinstance(v,np.integer): return int(v)
        if isinstance(v,np.bool_): return bool(v)
        return v
    return json.dumps(clean(value),ensure_ascii=False,allow_nan=False,indent=2)
