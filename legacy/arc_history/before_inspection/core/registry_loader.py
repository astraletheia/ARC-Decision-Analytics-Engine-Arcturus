import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def version():
    return (ROOT / 'VERSION').read_text().strip()
def load_registry():
    return json.loads((ROOT/'knowledge/registry.json').read_text(encoding='utf-8'))
