"""Extract literal/cached values from one OOXML sheet to a separate UTF-8 CSV.

No formula evaluation, workbook modification or style-based unit inference.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def extract(source,target):
    source=Path(source);target=Path(target)
    if target.exists(): raise ValueError('Target exists; refusing to overwrite')
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    with ZipFile(source) as archive:
        if sum(x.file_size for x in archive.infolist())>256*1024**2: raise ValueError('Expanded workbook exceeds 256 MB')
        workbook=ET.fromstring(archive.read('xl/workbook.xml'))
        sheets=workbook.findall('s:sheets/s:sheet',NS)
        if len(sheets)!=1: raise ValueError('Select a worksheet explicitly for multi-sheet workbooks')
        rel_id=sheets[0].get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        rels=ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))
        relative=next(r.get('Target') for r in rels if r.get('Id')==rel_id)
        path=relative.lstrip('/') if relative.startswith('/') else 'xl/'+relative
        strings=[]
        if 'xl/sharedStrings.xml' in archive.namelist():
            shared=ET.fromstring(archive.read('xl/sharedStrings.xml'))
            strings=[''.join(x.itertext()) if not x.findall('.//s:t',NS) else ''.join(t.text or '' for t in x.findall('.//s:t',NS)) for x in shared]
        root=ET.fromstring(archive.read(path));rows=[];formulas=0;missing_cache=0;maxcol=0
        for row in root.findall('s:sheetData/s:row',NS):
            cells={}
            for cell in row.findall('s:c',NS):
                letters=re.match(r'[A-Z]+',cell.get('r')).group();col=0
                for letter in letters: col=col*26+ord(letter)-64
                v=cell.find('s:v',NS);text=v.text if v is not None and v.text else ''
                if cell.find('s:f',NS) is not None:
                    formulas+=1
                    if v is None: missing_cache+=1
                if cell.get('t')=='s': text=strings[int(text)] if text else ''
                elif cell.get('t')=='inlineStr': text=''.join(t.text or '' for t in cell.findall('.//s:t',NS))
                cells[col-1]=text
            if cells and any(v!='' for v in cells.values()):
                rows.append((int(row.get('r')),cells));maxcol=max(maxcol,max(cells)+1)
        if missing_cache: raise ValueError('Formula cells without cached results; recalculate in Excel before export')
        with target.open('x',encoding='utf-8-sig',newline='') as output:
            writer=csv.writer(output)
            next_row=1
            for original_row,cells in rows:
                while next_row<original_row: writer.writerow(['']*maxcol);next_row+=1
                writer.writerow([cells.get(c,'') for c in range(maxcol)]);next_row=original_row+1
        if hashlib.sha256(source.read_bytes()).hexdigest()!=digest: raise RuntimeError('Source hash changed')
        return {'source_sha256':digest,'worksheet':sheets[0].get('name'),'rows_written_through':rows[-1][0] if rows else 0,'columns':maxcol,'formula_cached_values':formulas,'source_unchanged':True,'numeric_excel_dates':'preserved as stored; no unit inference','target':str(target.resolve())}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('source');parser.add_argument('target');args=parser.parse_args()
    print(json.dumps(extract(args.source,args.target),ensure_ascii=True))
