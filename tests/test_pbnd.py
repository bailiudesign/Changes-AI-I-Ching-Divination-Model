import sys,unittest,json,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import pbnd as p
from import_classics import convert

class TestPBND(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.db=p.load_database()
    def test_database(self):
        self.assertEqual(len(self.db),64)
        self.assertEqual(p.load_database(ROOT/'assets/Yiching-database-CN-rebuilt.csv'),self.db)
        self.assertEqual({x['Sequence'] for x in self.db.values()},set(range(1,65)))
    def test_legacy(self):
        r=p.cast([221,321,987],'interview',self.db)
        self.assertEqual((r['Index'],r['primary']['Name'],r['moving_line'],r['moving_line_label']),('1-5','姤卦',3,'九三'))
        self.assertEqual((r['nuclear']['Name'],r['transformed']['Name']),('乾卦','讼卦'))
        self.assertEqual(r['moving_line_text'],'九三：臀无肤，其行次且。厉，无大咎。')
    def test_travel(self):
        r=p.cast([675,452,138],'travel',self.db)
        self.assertEqual((r['Index'],r['moving_line'],r['primary']['Name'],r['transformed']['Name']),('4-3',6,'丰卦','离卦'))
    def test_pet(self):
        r=p.cast([567,243,176],'lost dog',self.db)
        self.assertEqual((r['Index'],r['moving_line'],r['primary']['Name'],r['transformed']['Name']),('3-7',2,'旅卦','鼎卦'))
    def test_invalid(self):
        for x in ([5,7,9],[579],[123,123,456],['012','234','345'],[1000,200,300],['+123','456','789'],[123.0,456,789]):
            with self.subTest(x=x),self.assertRaises(ValueError):p.cast(x,'question',self.db)
        with self.assertRaises(ValueError):p.cast([123,456,789],' ',self.db)
    def test_zero(self):
        r=p.cast([104,112,120],'q',self.db)
        self.assertEqual((r['Index'],r['moving_line']),('8-8',6))
    def test_exhaustive_384(self):
        for u in range(1,9):
            for l in range(1,9):
                for m in range(1,7):
                    # Distinct bases divisible by 8/8/6.
                    r=p.cast([104+l%8,208+u%8,300+m%6],'q',self.db)
                    b=r['primary']['bottom_to_top'];c=r['transformed']['bottom_to_top']
                    self.assertEqual(r['Index'],f'{u}-{l}')
                    self.assertEqual(r['moving_line'],m)
                    self.assertEqual([i+1 for i,(a,z) in enumerate(zip(b,c)) if a!=z],[m])
                    self.assertEqual(r['nuclear']['bottom_to_top'],b[1:4]+b[2:5])
                    self.assertEqual(r['body']['number'],u if m<=3 else l)
                    self.assertEqual(r['moving_line_text'],r['primary'][f'Line-{m}'])
    def test_nuclear_exception(self):
        r=p.cast([105,209,301],'q',self.db,'qian-kun-changed')
        bits=r['transformed']['bottom_to_top']
        self.assertEqual(r['nuclear']['bottom_to_top'],bits[1:4]+bits[2:5])
        r=p.cast([104,208,302],'q',self.db,'qian-kun-changed')
        bits=r['transformed']['bottom_to_top']
        self.assertEqual(r['nuclear']['bottom_to_top'],bits[1:4]+bits[2:5])
    def test_corrupt_database(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'bad.json';rows=[row.copy() for row in self.db.values()];path.write_text(json.dumps(rows[:-1]))
            with self.assertRaises(ValueError):p.load_database(path)
            rows[0]['Line-1']='invalid';path.write_text(json.dumps(rows))
            with self.assertRaises(ValueError):p.load_database(path)
    def test_relations(self):
        self.assertEqual(p.relation(4,3),'体生用');self.assertEqual(p.relation(3,4),'用生体')
        self.assertEqual(p.relation(1,5),'体克用');self.assertEqual(p.relation(5,1),'用克体')
        self.assertEqual(p.relation(1,2),'体用比和')
    def test_importer_schema(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'source.json';upstream={}
            for idx,row in self.db.items():
                upstream[idx.replace('-',',')]={'number':row['Sequence'],'title':row['Name'][:-1],'judgment':row['Judgement'][1:],'xiang':row['Image'],'lines':[row[f'Line-{i}'] for i in range(1,7)],'source':'fixture','revision':'test'}
            path.write_text(json.dumps({'hexagrams':upstream}),encoding='utf-8')
            self.assertEqual(len(convert(path)),64)
if __name__=='__main__':unittest.main()
