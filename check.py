"""Fixed precommitted tests; pass source module name after reviewing its code."""
import importlib, random, sys, itertools
from fractions import Fraction
from collections import Counter
m=importlib.import_module(sys.argv[1] if len(sys.argv)>1 else 'gpt')
rng=random.Random(20261228)
tests={name:[] for name in ('missing_slots','best_window','merge_bookings','top_labels','streak','split_budget','compact_runs','earliest_gap','net_changes','nearest_value','decode_ranges','rotation_offset')}
def add(name,args,expected): tests[name].append((args,expected))
def merge_ref(intervals):
    points=sorted({p for s,e in intervals for p in range(s,e)})
    return [(g[0],g[-1]+1) for _,it in itertools.groupby(enumerate(points),lambda ip:ip[0]-ip[1]) if (g:=[p for i,p in it])]
for i in range(100):
    n=rng.randint(0,25); used=[rng.randint(1,max(n,1)) for _ in range(rng.randint(0,30))]
    add('missing_slots',(n,used),sorted(set(range(1,n+1))-set(used)))
    a=[rng.randint(-9,9) for _ in range(rng.randint(1,25))]; k=rng.randint(1,len(a)); sums=[sum(a[j:j+k]) for j in range(len(a)-k+1)]; v=max(sums)
    add('best_window',(a,k),(sums.index(v),v))
    iv=[tuple(sorted(rng.sample(range(-10,25),2))) for _ in range(rng.randint(0,15))]
    add('merge_bookings',(iv,),merge_ref(iv))
    labels=[rng.choice('abcde') for _ in range(rng.randint(0,25))]; k=rng.randint(0,8)
    add('top_labels',(labels,k),sorted(set(labels),key=lambda v:(-labels.count(v),v))[:k])
    seq=[rng.randrange(10) for _ in range(rng.randint(0,20))]
    exp=max((j-i+1 for i in range(len(seq)) for j in range(i,len(seq)) if all(seq[x]<seq[x+1] for x in range(i,j))),default=0)
    add('streak',(seq,),exp)
    total=rng.randint(0,100); w=[rng.randint(1,20) for _ in range(rng.randint(1,8))]; exact=[Fraction(total*x,sum(w)) for x in w]; parts=[int(x) for x in exact]
    for j in sorted(range(len(w)),key=lambda j:(-(exact[j]-parts[j]),j))[:total-sum(parts)]: parts[j]+=1
    add('split_budget',(total,w),parts)
    s=''.join(rng.choices('aaab😀',k=rng.randint(0,30))); cuts=[0]+[j for j in range(1,len(s)) if s[j]!=s[j-1]]+[len(s)]
    add('compact_runs',(s,),[(s[a],b-a) for a,b in zip(cuts,cuts[1:]) if a<b])
    lo=rng.randint(-5,5); hi=lo+rng.randint(0,20); d=rng.randint(1,15)
    add('earliest_gap',(iv,lo,hi,d),next((start for start in range(lo,hi-d+1) if all(start+d<=s or start>=e for s,e in iv)),None))
    entries=[(rng.choice('abcde'),rng.randint(-5,5)) for _ in range(rng.randint(0,25))]; keys=set(key for key,_ in entries)
    expected={key:sum(x for k,x in entries if k==key) for key in keys}; add('net_changes',(entries,),{k:v for k,v in expected.items() if v})
    seq=sorted(rng.randint(-20,20) for _ in range(rng.randint(1,25))); t=rng.randint(-30,30); add('nearest_value',(seq,t),min(seq,key=lambda x:(abs(x-t),x)))
    ranges=[tuple(sorted([rng.randint(0,15),rng.randint(0,15)])) for _ in range(rng.randint(1,12))]
    st=','.join(str(a) if a==b else f'{a}-{b}' for a,b in ranges); add('decode_ranges',(st,),sorted({i for a,b in ranges for i in range(a,b+1)}))
    s=''.join(rng.choices('abc',k=rng.randint(0,15))); t=''.join(rng.choices('abc',k=len(s))) if rng.random()<0.5 else s[(offset:=rng.randrange(max(1,len(s)))):]+s[:offset]
    add('rotation_offset',(s,t),next((i for i in range(max(1,len(s))) if s[i:]+s[:i]==t),-1))
add('split_budget',(2,[1,1,1]),[1,1,0])
add('rotation_offset',('aaaa','aaaa'),0)
add('rotation_offset',('abcd','dabc'),3)
add('earliest_gap',([(4,5),(8,19)],0,18,4),0)
add('earliest_gap',([(0,10)],0,10,1),None)
add('best_window',([-2,-2,-2],2),(0,-4))
total=0
for name,cases in tests.items():
    problems=[]
    for args,expected in cases:
        try:
            result=getattr(m,name)(*args)
            if result!=expected: problems.append((args,expected,result))
        except Exception as e: problems.append((args,expected,repr(e)))
    passed=len(cases)-len(problems); total+=passed
    print(f'{name}: {passed}/{len(cases)}')
    if problems: print('  First failure:',problems[0])
print(f'TOTAL: {total}/{sum(map(len,tests.values()))}')
