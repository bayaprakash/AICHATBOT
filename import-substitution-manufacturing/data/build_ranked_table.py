import json, sys, csv
S=sys.argv[1]
desc={x['id']:x['text'].split(' - ',1)[-1].strip(' -:') for x in json.load(open(f'{S}/ct/HS.json'))['results']}
def load(y):
    t={}
    for r in json.load(open(f'{S}/ct/imp_{y}.json')):
        if r['customsCode']!='C00' or r['motCode']!=0 or r['partner2Code']!=0: continue
        t.setdefault(r['cmdCode'],{})[r['partnerCode']]=r['primaryValue']
    return t
a,b=load(2025),load(2022)
tot25=sum(v.get(0,0) for v in a.values())
print('codes',len(a),len(b),'sum2025 $B',round(tot25/1e9,1))
excl=('27','71','15','31','26','10','12','08','07','09','03','02','04','17','18','23','25','28','47','72','74','76','88','89','93','97','98','99','24','05','06','11','13','14','16','19','20','21','22','01','41','43','44','45','46','50','51','52','53')
rows=[]
for c,v in a.items():
    t=v.get(0,0); ch=v.get(156,0)
    if t<5e7: continue
    t22=b.get(c,{}).get(0,0)
    g=((t/t22)**(1/3)-1)*100 if t22>0 else None
    rows.append(dict(hs6=c,chapter=c[:2],desc=desc.get(c,'')[:90],imp2025_musd=round(t/1e6,1),china_pct=round(100*ch/t,1),imp2022_musd=round(t22/1e6,1),cagr22_25=None if g is None else round(g,1),manufacturable=c[:2] not in excl))
rows.sort(key=lambda r:-r['imp2025_musd'])
with open(f'{S}/ct/india_imports_hs6_over50m_2025.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
m=[r for r in rows if r['manufacturable']]
print('>50M codes',len(rows),'sum $B',round(sum(r['imp2025_musd'] for r in rows)/1e3,1),'| manufacturable',len(m),round(sum(r['imp2025_musd'] for r in m)/1e3,1))
