import ast
import hashlib
import importlib
import json
from pathlib import Path
import unittest
from core.registry_loader import ROOT

class PackageLayout(unittest.TestCase):
    def test_old_imports_forward_to_the_same_functions(self):
        from analysis.data_quality import audit as old_audit
        from analysis.data_quality import semantics as old_semantics
        from core import automatic_audit as old_auto
        from core.dataset_registration import register_csv as old_register
        from data_engine import audit,semantics,automatic_audit
        from data_engine.loader import read_csv
        from data_engine.dataset_registration import register_csv
        from core.serialization import safe_json
        self.assertIs(old_audit.audit,audit.audit)
        self.assertIs(old_audit.read_csv,read_csv)
        self.assertIs(old_audit.safe_json,safe_json)
        self.assertIs(old_semantics.label_audit,semantics.label_audit)
        self.assertIs(old_auto.ensure_audit,automatic_audit.ensure_audit)
        self.assertIs(old_register,register_csv)
    def test_migration_source_and_moved_file_hashes(self):
        archive=ROOT/'legacy/alt_history/archive/v2.2.4'
        manifest=json.loads((archive/'manifest.json').read_text(encoding='utf-8'))
        self.assertGreater(len(manifest),0)
        for relative,digest in manifest.items():
            self.assertEqual(hashlib.sha256((archive/relative).read_bytes()).hexdigest(),digest,relative)
        moves=json.loads((ROOT/'legacy/alt_history/archive/migrations/reorganization_v2.2.5.json').read_text())['moves']
        for original,record in moves.items():
            self.assertFalse((ROOT/original).exists())
            self.assertEqual(hashlib.sha256((ROOT/'legacy/alt_history'/record['target']).read_bytes()).hexdigest(),record['sha256'])
    def test_core_audit_algorithms_preserved_as_ast(self):
        old=ast.parse((ROOT/'legacy/alt_history/archive/v2.2.4/analysis/data_quality/audit.py').read_text(encoding='utf-8'))
        def function(tree,name):
            node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
            for child in ast.walk(node):
                if isinstance(child,ast.ImportFrom) and child.module=='analysis.data_quality.semantics': child.module='data_engine.semantics'
            return ast.dump(node,include_attributes=False)
        for name,path in [('read_csv','data_engine/loader.py'),('audit','data_engine/audit.py'),('safe_json','core/serialization.py')]:
            new=ast.parse((ROOT/path).read_text(encoding='utf-8'))
            self.assertEqual(function(old,name),function(new,name),name)
    def test_data_and_analysis_packages_do_not_import_ui(self):
        for package in ['data_engine','engineering','machine_learning']:
            importlib.import_module(package)
            for source in (ROOT/package).glob('*.py'):
                tree=ast.parse(source.read_text(encoding='utf-8'))
                for node in ast.walk(tree):
                    if isinstance(node,ast.ImportFrom):
                        self.assertFalse((node.module or '').startswith(('streamlit','app.')),str(source))
                    if isinstance(node,ast.Import):
                        self.assertFalse(any(a.name.startswith(('streamlit','app.')) for a in node.names),str(source))
    def test_runtime_uses_canonical_data_paths(self):
        for folder in ['app','core','data_engine']:
            for source in (ROOT/folder).glob('*.py'):
                if source.relative_to(ROOT).as_posix() in ['core/automatic_audit.py','core/dataset_registration.py']: continue
                text=source.read_text(encoding='utf-8')
                self.assertNotIn('from analysis.data_quality',text,str(source))
                self.assertNotIn('from core.automatic_audit',text,str(source))
                self.assertNotIn('from core.dataset_registration',text,str(source))
