"""Current identity, historical preservation and current documentation contracts."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from core.registry_loader import ROOT, version
from legacy.builder import build_html


class ARCIdentity(unittest.TestCase):
    def test_current_identity_and_html_export(self):
        self.assertEqual(version(), '0.1.3-dev')
        self.assertTrue((ROOT/'ARC.py').is_file())
        self.assertFalse((ROOT/'ALT.py').exists())
        html=build_html()
        for marker in ['ARC', 'v0.1.3', 'ANALYSIS ROUTING CORE', 'arcHost', 'arcDashboard']:
            self.assertIn(marker, html)
        for marker in ['__ARC_VERSION__', '/*__ARC_PAYLOAD__*/', 'ALT Engineering System', 'altDashboard']:
            self.assertNotIn(marker, html)

    def test_predecessor_snapshot_and_relocated_docs_unchanged(self):
        history=ROOT/'legacy/alt_history'
        snapshot=history/'source_v2.2.5'
        manifest=json.loads((snapshot/'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(len(manifest), 82)
        for relative,digest in manifest.items():
            self.assertEqual(hashlib.sha256((snapshot/relative).read_bytes()).hexdigest(), digest, relative)
            relocated=None
            if relative.startswith('docs/'): relocated=history/relative
            elif relative in ['Readme.md','CHANGELOG.md','ROADMAP.md']: relocated=history/'root_documents'/relative
            if relocated:
                self.assertEqual(hashlib.sha256(relocated.read_bytes()).hexdigest(), digest, relative)
        for name in ['registry.json','source_info.json','rule_overrides.json']:
            self.assertEqual((ROOT/'knowledge'/name).read_bytes(), (snapshot/'knowledge'/name).read_bytes())

    def test_current_markdown_links_resolve(self):
        paths=[ROOT/'Readme.md', ROOT/'CHANGELOG.md', ROOT/'ROADMAP.md']+list((ROOT/'docs').glob('*.md'))
        for path in paths:
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if '://' in target or target.startswith('#'): continue
                self.assertTrue((path.parent/target.split('#')[0]).exists(), f'{path}: {target}')

    def test_release_goal_is_not_marked_complete(self):
        changelog=(ROOT/'CHANGELOG.md').read_text(encoding='utf-8')
        self.assertIn('- [ ]', (ROOT/'docs/STATUS.md').read_text(encoding='utf-8'))
        readme=(ROOT/'Readme.md').read_text(encoding='utf-8')
        current=version()
        if current.endswith('-dev'):
            self.assertIn('[0.1.3-dev]', changelog)
            self.assertIn('개발 중', readme)
        else:
            self.assertIn('[0.1.2]', changelog)
            self.assertIn('Stable Development Release', changelog)
            self.assertIn('v0.1.2', readme)
            self.assertNotIn('개발 중', readme)
