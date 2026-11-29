"""Read-only CSV loading and file-format checks."""
import csv
import hashlib
import io
import pandas as pd

def read_csv(raw,encoding='auto',separator='auto',limit_mb=50):
    if not raw or len(raw)>limit_mb*1024**2: raise ValueError('Empty file or file exceeds configured 50 MB limit')
    if raw.startswith(b'PK\x03\x04'):
        raise ValueError('이 파일은 텍스트 CSV가 아닌 ZIP 기반 파일입니다. Excel 파일의 확장자만 CSV로 바꾼 경우 Excel에서 CSV UTF-8로 다른 이름으로 저장한 뒤 등록하세요.')
    if raw.startswith(bytes.fromhex('d0cf11e0a1b11ae1')):
        raise ValueError('이 파일은 Excel XLS 형식입니다. 확장자 변경 대신 CSV UTF-8로 내보낸 뒤 등록하세요.')
    errors=[]
    for enc in (['utf-8-sig','cp949','utf-16'] if encoding=='auto' else [encoding]):
        try:
            text=raw.decode(enc)
            if '\x00' in text: raise ValueError('Binary content')
            if separator=='auto':
                try: sep=csv.Sniffer().sniff(text[:65536],delimiters=',;\t|').delimiter
                except csv.Error: sep=','
            else: sep=separator
            df=pd.read_csv(io.StringIO(text),sep=sep,on_bad_lines='error',low_memory=False)
            if len(df.columns)==0 or df.empty: raise ValueError('CSV has no data rows')
            if len(df)>2_000_000 or df.memory_usage(deep=True).sum()>512*1024**2: raise ValueError('Decoded data exceeds memory/row limit')
            return df,{'encoding':enc,'separator':sep,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
        except (UnicodeError,ValueError,csv.Error,pd.errors.ParserError) as exc: errors.append(str(exc))
    raise ValueError('CSV parse failed: '+'; '.join(errors))
