import json, sys, time, urllib.request, os
S=sys.argv[1]; year=sys.argv[2]
codes=sorted({x['id'] for x in json.load(open(f'{S}/ct/HS.json'))['results'] if len(x['id'])==6})
out=f'{S}/ct/imp_{year}.json'; rows=[]
for i in range(0,len(codes),150):
    b=','.join(codes[i:i+150])
    url=f'https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=699&period={year}&partnerCode=0,156&flowCode=M&cmdCode={b}'
    for t in range(5):
        try:
            d=json.load(urllib.request.urlopen(url,timeout=60))
            if d.get('error'): raise Exception(d['error'])
            rows+= [{k:r[k] for k in ('cmdCode','partnerCode','primaryValue','qty','qtyUnitCode','customsCode','motCode','partner2Code')} for r in d['data']]
            if d.get('count',0)>=500: print('CAP',i,file=sys.stderr)
            break
        except Exception as e:
            print('retry',i,e,file=sys.stderr); time.sleep(5*(t+1))
    time.sleep(1.2)
json.dump(rows,open(out,'w')); print(year,len(rows))
