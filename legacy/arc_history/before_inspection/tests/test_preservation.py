import ast
import hashlib
import json
import unittest
from pathlib import Path
from core.registry_loader import ROOT,load_registry
class Preservation(unittest.TestCase):
    def test_registry(self):
        raw=(ROOT/'legacy/alt_history/archive/v2.0.0/ALT.py').read_bytes()
        tree=ast.parse(raw.decode('utf-8-sig'))
        original=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='REGISTRY_JSON')
        self.assertEqual(json.loads(original),load_registry())
        self.assertEqual(hashlib.sha256(raw).hexdigest(),json.loads((ROOT/'knowledge/source_info.json').read_text())['source_sha256'])
    def test_build(self):
        from legacy.builder import build_html
        self.assertIn('createEDSS',build_html())
