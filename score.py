import json
from pathlib import Path
keys=json.loads(Path('keys.json').read_text())
def answers(kind):
    return {p[0].strip():p[1].strip() for ln in Path(f'responses_{kind}.txt').read_text().splitlines() if ln.strip() for p in [ln.split('|')]}
for kind in ['raw','normalized']:
    a=answers(kind); k=keys[kind]; correct=[i for i in k if k[i]==a[i]]
    print(kind, len(correct), '/',len(k),'correct:',','.join(correct))
a=answers('raw'); subset=keys['normalized']
print('raw comparable subset:',sum(a[i]==keys['raw'][i] for i in subset),'/',len(subset))
a=answers('quality');k=keys['quality']
print('quality: ties',sum(v=='равны' for v in a.values()),'Claude',sum(v==k[i] for i,v in a.items()),'GPT',sum(v in ['A','B'] and v!=k[i] for i,v in a.items()))
