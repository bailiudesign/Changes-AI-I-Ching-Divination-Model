#!/usr/bin/env python3
"""Optional local conversion of a user-obtained, rights-cleared ancient-text JSON.
Expected schema: hexagrams['upper,lower'] with number, title, judgment, xiang,
lines[6], source, revision. Never downloads or overwrites the default database.
"""
import argparse,csv,json
from pathlib import Path
from pbnd import EXPECTED,NAMES,FIELDS,load_database

def convert(source):
    data=json.loads(Path(source).read_text(encoding='utf-8'))['hexagrams']
    rows=[]
    for idx,seq in sorted(EXPECTED.items(),key=lambda kv:kv[1]):
        r=data[idx.replace('-',',')]
        if r['number']!=seq or r['title']!=NAMES[seq-1] or len(r['lines'])!=6:
            raise ValueError(f'Mismatch in upstream row {idx}')
        row={'Sequence':seq,'Index':idx,'Name':r['title']+'卦',
             'Judgement':chr(0x4dc0+seq-1)+r['judgment'],'Image':r['xiang']}
        row.update({f'Line-{i}':s for i,s in enumerate(r['lines'],1)})
        row.update({'TextStatus':'external transcription imported; not independently collated',
                    'ReferenceURL':r.get('source',''),'SourceRevision':str(r.get('revision',''))})
        rows.append(row)
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output_dir',type=Path);a=p.parse_args()
    if a.output_dir.exists(): p.error('Output directory must not already exist.')
    rows=convert(a.source)
    a.output_dir.mkdir(parents=True)
    out=a.output_dir/'hexagrams.json';out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    try: load_database(out)
    except Exception:
        out.unlink();a.output_dir.rmdir();raise
    with (a.output_dir/'hexagrams.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print('Imported 64 records; structurally validated. Compare the source edition separately.')
if __name__=='__main__':main()
