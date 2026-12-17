import json,sys,urllib.request,time
S=sys.argv[1]; codes=sys.argv[2]
res={}
for y in ('2025','2026'):
  for m in range(1,9):
    p=f'{y}{m:02d}'
    url=f'https://comtradeapi.un.org/public/v1/preview/C/M/HS?reporterCode=699&period={p}&partnerCode=0&flowCode=M&cmdCode={codes}'
    for t in range(6):
        try:
            d=json.load(urllib.request.urlopen(url,timeout=60))
            if 'data' not in d: raise Exception(str(d)[:80])
            break
        except Exception as e: time.sleep(8*(t+1))
    for r in d['data']:
        if r['customsCode']=='C00' and r['motCode']==0 and r['partner2Code']==0:
            res.setdefault(r['cmdCode'],{}).setdefault(y,0); res[r['cmdCode']][y]+=r['primaryValue']
    time.sleep(3)
json.dump(res,open(f'{S}/ct/monthly_janaug.json','w'))
for c,v in sorted(res.items()):
    a,b=v.get('2026',0),v.get('2025',0); print(c,round(a/1e6,1),round(b/1e6,1),f"{100*(a/b-1):+.0f}%" if b else 'n/a')
