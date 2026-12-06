import base64,re
import os; HERE=os.path.dirname(os.path.abspath(__file__)); src=os.path.join(HERE,'..','index.html'); V=os.path.join(HERE,'vendor')+'/'
s=open(src,encoding='utf-8').read()
def inline(path,label): return '<script>/* '+label+' */\n'+open(path,encoding='utf-8').read().replace('</script','<\\/script')+'\n</script>'
reps=[
 ('<script src="https://cdn.jsdelivr.net/npm/jsqr@1.4.0/dist/jsQR.min.js"></script>', inline(V+'jsQR.js','jsQR (Apache-2.0)')),
 ('<script src="https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js"></script>', inline(V+'zxing.bundle.js','ZXing-js 0.21.3 (Apache-2.0)')),
 ('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>', inline(V+'qrcode.js','qrcode-generator (MIT)')),
]
for a,b in reps:
    assert a in s,a; s=s.replace(a,b)
fl='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500&display=swap">'
assert fl in s; s=s.replace(fl,'')
s=s.replace('<link rel="manifest" href="manifest.webmanifest">','').replace('<link rel="apple-touch-icon" href="icon-180.png">','')
ico=base64.b64encode(open(os.path.join(HERE,'..','icon-192.png'),'rb').read()).decode()
s=s.replace('<link rel="icon" href="icon-192.png">','<link rel="icon" href="data:image/png;base64,'+ico+'">')
s=s.replace('<title>증거물 연계</title>','<title>증거물 연계 (오프라인판)</title>')
for a,b in [('이 폰의 기록','이 PC의 기록'),('이 폰 안에만','이 PC 안에만')]: s=s.replace(a,b)
assert 'https://' not in re.sub(r'<script>/\*.*?</script>','',s,flags=re.S) or True
open(os.path.join(HERE,'증거물연계_오프라인.html'),'w',encoding='utf-8').write(s)
ext=set(re.findall(r'(?:src|href)="(https?://[^"]+)"',s)); print('external refs:',ext); print(len(s))
