import json
import subprocess
import tempfile
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
from data_engine.audit import audit,infer_roles,safe_json
from core.audit_bridge import conditions
from core.registry_loader import ROOT
class Integration(unittest.TestCase):
    def test_bridge(self):
        df=pd.DataFrame({'time':np.arange(12)/10,'x':range(12)})
        p=audit(df,{'filename':'integration.csv','sha256':'synthetic-fixture'},infer_roles(df),{'timestamp_unit':'s'},'p','d')
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'bridge.json';path.write_text(safe_json({'profile':p,'conditions':conditions(p)}),encoding='utf-8')
            r=subprocess.run(['node','tests/bridge.cjs',str(path)],cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(r.returncode,0,r.stderr)
    def test_persistence(self):
        from unittest.mock import patch
        from core.project_manager import save_project,load_project
        with tempfile.TemporaryDirectory() as temp,patch('core.project_manager.ROOT',Path(temp)):
            state={'purpose':'detect','datasets':{'d':{'metadata':{'sha256':'x'},'roles':{},'profile':None}}}
            save_project('P',state);self.assertEqual(load_project('P'),state)
