#!/usr/bin/env python3
"""Changes PBND: deterministic three-number casting, with exact Index lookup."""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / 'assets' / 'hexagrams.json'
# Each tuple is bottom-to-top. A one is yang, a zero yin.
TRIGRAMS = {
    1: ('乾','天','金',(1,1,1)), 2: ('兑','泽','金',(1,1,0)),
    3: ('离','火','火',(1,0,1)), 4: ('震','雷','木',(1,0,0)),
    5: ('巽','风','木',(0,1,1)), 6: ('坎','水','水',(0,1,0)),
    7: ('艮','山','土',(0,0,1)), 8: ('坤','地','土',(0,0,0)),
}
BITS_TO_TRIGRAM = {v[3]: k for k,v in TRIGRAMS.items()}
# Rows are upper trigrams, columns lower trigrams (先天卦数).
KING_WEN = (
    (1,10,13,25,44,6,33,12),
    (43,58,49,17,28,47,31,45),
    (14,38,30,21,50,64,56,35),
    (34,54,55,51,32,40,62,16),
    (9,61,37,42,57,59,53,20),
    (5,60,63,3,48,29,39,8),
    (26,41,22,27,18,4,52,23),
    (11,19,36,24,46,7,15,2),
)
NAMES = '乾 坤 屯 蒙 需 讼 师 比 小畜 履 泰 否 同人 大有 谦 豫 随 蛊 临 观 噬嗑 贲 剥 复 无妄 大畜 颐 大过 坎 离 咸 恒 遁 大壮 晋 明夷 家人 睽 蹇 解 损 益 夬 姤 萃 升 困 井 革 鼎 震 艮 渐 归妹 丰 旅 巽 兑 涣 节 中孚 小过 既济 未济'.split()
EXPECTED = {f'{u}-{l}': KING_WEN[u-1][l-1] for u in range(1,9) for l in range(1,9)}
GENERATES = dict(zip('木火土金水','火土金水木'))
CONTROLS = dict(zip('木土水火金','土水火金木'))
FIELDS = ['Sequence','Index','Name','Judgement','Image'] + [f'Line-{i}' for i in range(1,7)]


def parse_numbers(values):
    if len(values) != 3:
        raise ValueError('Exactly three distinct three-digit numbers are required.')
    strings = [str(x) for x in values]
    if any(not re.fullmatch(r'[1-9][0-9]{2}', s) for s in strings):
        raise ValueError('Each number must have exactly three ASCII digits, 100–999; no leading zero.')
    nums = list(map(int, strings))
    if len(set(nums)) != 3:
        raise ValueError('Numbers must be distinct; preserve their original order.')
    return nums


def remainder(n, divisor):
    return n % divisor or divisor


def index_of(bits):
    return f'{BITS_TO_TRIGRAM[tuple(bits[3:])]}-{BITS_TO_TRIGRAM[tuple(bits[:3])]}'


def line_label(i, bit):
    y = '九' if bit else '六'
    return ('初'+y if i == 1 else '上'+y if i == 6 else y+'二三四五'[i-2])


def load_database(path=DEFAULT_DB):
    path = Path(path)
    if path.suffix.lower() == '.csv':
        with path.open(encoding='utf-8-sig',newline='') as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            r['Sequence'] = int(r['Sequence'])
    else:
        with path.open(encoding='utf-8') as f:
            rows = json.load(f)
    if not isinstance(rows,list):
        raise ValueError('Database must be a list of records or a CSV table.')
    db = {}
    for row in rows:
        if not isinstance(row,dict) or any(k not in row for k in FIELDS):
            raise ValueError('Invalid schema; all legacy fields are required.')
        idx = row['Index']
        if idx in db or idx not in EXPECTED or row['Sequence'] != EXPECTED[idx]:
            raise ValueError(f'Invalid, duplicate or mismatched index: {idx}')
        if row['Name'] != NAMES[row['Sequence']-1]+'卦':
            raise ValueError(f'Unexpected hexagram name at {idx}.')
        u,l = map(int,idx.split('-'))
        bits = TRIGRAMS[l][3] + TRIGRAMS[u][3]
        for field in FIELDS[3:]:
            if not isinstance(row[field],str) or not row[field].strip():
                raise ValueError(f'Missing text: {idx} / {field}')
        for i,bit in enumerate(bits,1):
            if not row[f'Line-{i}'].startswith(line_label(i,bit)):
                raise ValueError(f'Line label mismatches yin/yang: {idx}, Line-{i}')
        db[idx] = row
    if set(db) != set(EXPECTED):
        raise ValueError('Database must have exactly 64 unique Index values.')
    return db


def relation(ti,yong):
    a,b = TRIGRAMS[ti][2],TRIGRAMS[yong][2]
    if a == b: return '体用比和'
    if GENERATES[b] == a: return '用生体'
    if GENERATES[a] == b: return '体生用'
    if CONTROLS[a] == b: return '体克用'
    if CONTROLS[b] == a: return '用克体'
    raise AssertionError('Unclassified five-element pair')


def trigram(n):
    name,nature,element,bits = TRIGRAMS[n]
    return {'number':n,'name':name,'nature':nature,'element':element,'bottom_to_top':list(bits)}


def lookup(db,idx):
    # No fallback by name, sequence, or an invented text.
    row = db[idx].copy()
    u,l = map(int,idx.split('-'))
    bits = TRIGRAMS[l][3] + TRIGRAMS[u][3]
    row.update({'Upper':trigram(u),'Lower':trigram(l),
                'Symbol':chr(0x4dc0+row['Sequence']-1),
                'bottom_to_top':list(bits),
                'diagram_top_to_bottom':['━━━━━━' if b else '━━  ━━' for b in reversed(bits)]})
    return row


def cast(numbers, question, db, nuclear_mode='standard'):
    if not isinstance(question,str) or not question.strip():
        raise ValueError('A clear nonempty divination question is required.')
    a,b,c = parse_numbers(numbers)
    lower,upper,moving = remainder(a,8),remainder(b,8),remainder(c,6)
    idx = f'{upper}-{lower}'
    base = lookup(db,idx)
    bits = base['bottom_to_top']
    changed = bits.copy(); changed[moving-1] ^= 1
    changed_idx = index_of(changed)
    if nuclear_mode not in ('standard','qian-kun-changed'):
        raise ValueError('Unknown nuclear mode.')
    # The alternate mode implements the classic 乾坤互其变卦 exception explicitly.
    src = changed if nuclear_mode=='qian-kun-changed' and idx in ('1-1','8-8') else bits
    nuclear_idx = index_of(src[1:4]+src[2:5])
    ti,yong = (upper,lower) if moving <= 3 else (lower,upper)
    final_yong = BITS_TO_TRIGRAM[tuple(changed[:3] if moving <= 3 else changed[3:])]
    return {'method':'changes-pbnd-3-v1','question':question.strip(),'numbers':[a,b,c],
            'remainders':{'first_lower':lower,'second_upper':upper,'third_moving':moving},
            'Index':idx,'moving_line':moving,'moving_line_label':line_label(moving,bits[moving-1]),
            'moving_line_text':base[f'Line-{moving}'],
            'primary':base,'nuclear':lookup(db,nuclear_idx),'transformed':lookup(db,changed_idx),
            'nuclear_mode':nuclear_mode,'body':trigram(ti),'use':trigram(yong),
            'transformed_use':trigram(final_yong),'primary_relation':relation(ti,yong),
            'transformed_relation':relation(ti,final_yong),
            'notice':'Symbolic cultural interpretation, not verified forecasting or evidence of real-world facts.'}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('numbers',nargs='*',help='Three distinct integers, in original order')
    p.add_argument('--question','-q')
    p.add_argument('--db',type=Path,default=DEFAULT_DB)
    p.add_argument('--lookup',metavar='UPPER-LOWER',help='Look up a single Index without casting')
    p.add_argument('--validate-db',action='store_true')
    p.add_argument('--nuclear-mode',choices=('standard','qian-kun-changed'),default='standard')
    args=p.parse_args(argv)
    try:
        db=load_database(args.db)
        if args.validate_db: out={'status':'ok','records':len(db),'line_count':len(db)*6,'scope':'schema, indices and line labels; not philological verification'}
        elif args.lookup:
            if args.lookup not in db: raise ValueError('Index must be upper-lower, each 1–8.')
            out=lookup(db,args.lookup)
        else: out=cast(args.numbers,args.question,db,args.nuclear_mode)
        print(json.dumps(out,ensure_ascii=False,indent=2))
    except (OSError,ValueError,KeyError,TypeError) as exc:
        p.exit(2,f'Error: {exc}\n')


if __name__=='__main__': main()
