#!/usr/bin/env python3
"""Offline semantic/schema checks and weighted inventory-planner smoke tests.
This is NOT the production C# engine. The GitHub Actions workflow also runs the pinned
actual CLI validator and AutoPlayer on the published candidate before catalog listing.
"""
import argparse,collections,itertools,json,random,statistics,hashlib,zipfile
from pathlib import Path
from functools import lru_cache
from jsonschema import Draft202012Validator
from PIL import Image
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_text())
def check(root,schemas,manifest=True):
    data={p.stem:j(p) for p in root.glob('*.json')}
    locale=j(root/'localization/en-US.json')
    version=data.get('manifest',{}).get('formatVersion',1)
    for n,d in data.items():
        if n=='manifest' and not manifest:continue
        sch=schemas/f'v{version}'/'zone'/f'{n}.schema.json'
        if not sch.exists():sch=schemas/'v1'/'zone'/f'{n}.schema.json'
        Draft202012Validator(j(sch)).validate(d)
    Draft202012Validator(j(schemas/'v1/zone/localization.schema.json')).validate(locale)
    ids={n:{v['id']:v for v in data[n]} for n in ['items','generators','recipes','projects','decorations','orders','rewards','challenges']}
    for n,x in ids.items():assert len(x)==len(data[n]),n
    for n in ['items','generators','projects','decorations','orders','challenges']:
        for v in ids[n].values():assert v['nameKey'] in locale,v['id']
    z=data['zone'];assert z['nameKey'] in locale and z['descriptionKey'] in locale
    items=ids['items'];projects=ids['projects'];decs=ids['decorations'];rewards=ids['rewards']
    def match(s,i):return s.get('itemId')==i or 'tag' in s and s['tag'] in items[i]['tags']
    def allowed(s):return [i for i in items if match(s,i)]
    def accepts(r,a,b):
        ins=[s for s in r['inputs'] for _ in range(s['quantity'])]
        return (match(ins[0],a) and match(ins[1],b)) or (match(ins[1],a) and match(ins[0],b))
    for a,b in itertools.combinations_with_replacement(items,2):
        assert sum(accepts(r,a,b) for r in ids['recipes'].values())<=1,(a,b)
    for x in data['recipes']+data['generators']:
        assert len(set(o['itemId'] for o in x['outputs']))==len(x['outputs'])
        assert sum(o['weight'] for o in x['outputs'])<=2147483647
        assert all(o['itemId'] in items for o in x['outputs'])
    for x in data['recipes']+data['decorations']+data['orders']:
        rs=x.get('requirements',x.get('inputs',[]));assert all(allowed(s) for s in rs),x['id']
        assert len({s.get('tag',s.get('itemId')) for s in rs})==len(rs),x['id']
    board=data['board'];used=set()
    for p in board['blockedCells']+board['initialPlacements']:
        at=(p['x'],p['y']);assert 0<=at[0]<board['width'] and 0<=at[1]<board['height'] and at not in used;used.add(at)
        assert p.get('itemId') is None or p['itemId'] in items
        assert p.get('generatorId') is None or p['generatorId'] in ids['generators']
    assert len(used)<board['width']*board['height']
    layout=data['layout'];sl={s['id']:s for s in layout['slots']}
    def cells(r):return {(x,y) for x in range(r['x'],r['x']+r['width']) for y in range(r['y'],r['y']+r['height'])}
    used=set()
    for r in layout['slots']+layout['freeDecorationAreas']:
        c=cells(r);assert not used&c;used|=c
        assert min(x for x,y in c)>=0 and min(y for x,y in c)>=0 and max(x for x,y in c)<layout['width'] and max(y for x,y in c)<layout['height']
    assert len(sl)==len(layout['slots'])
    assert len({p['slotId'] for p in projects.values()})==len(projects)
    assert set(z['completionProjectIds'])==set(projects)
    fixed=[]
    for p in projects.values():
        assert p['slotId'] in sl; fixed+=p['decorations']
        assert all(d in decs and decs[d]['placementType']=='fixedSlot' for d in p['decorations'])
        assert all(r in rewards for r in p['firstCompletionRewards'])
    assert len(fixed)==len(set(fixed)) and set(fixed)=={x['id'] for x in decs.values() if x['placementType']=='fixedSlot'}
    for d in decs.values():
        if d.get('footprint'):assert any(r['width']>=d['footprint']['width'] and r['height']>=d['footprint']['height'] for r in layout['freeDecorationAreas'])
    for g in ids['generators'].values():assert any(items[o['itemId']]['recyclable'] for o in g['outputs'])
    active={p['generatorId'] for p in board['initialPlacements'] if 'generatorId'in p}
    done=set()
    def obtainable():
        found={o['itemId'] for g in active for o in ids['generators'][g]['outputs']}
        while True:
            n=found|{o['itemId'] for r in data['recipes'] if all(found.intersection(allowed(s)) for s in r['inputs']) for o in r['outputs']}
            if n==found:return n
            found=n
    for p in data['projects']:
        assert set(p['prerequisites'])<=done
        reach=obtainable()
        for did in p['decorations']:
            assert all(reach.intersection(allowed(s)) for s in decs[did]['requirements']),(p['id'],did)
        done.add(p['id'])
        for rid in p['firstCompletionRewards']:
            for a in rewards[rid]['actions']:
                if a['type']=='unlockGenerator':
                    assert a['generatorId'] in ids['generators'] and a['generatorId'] not in active
                    active.add(a['generatorId'])
    reach=obtainable();assert set(items)<=reach
    for x in data['orders']+data['decorations']:
        assert set(x['prerequisites'])<=done
        assert all(reach.intersection(allowed(s)) for s in x['requirements'])
        for id in x.get('rewardIds',[]):assert id in rewards
    for c in data['challenges']:
        cond=c['condition']
        assert set(cond.get('itemIds',[]))<=reach
        assert set(cond.get('recipeIds',[]))<=set(ids['recipes'])
    if manifest:
        m=data['manifest'];assert set(m['files'])=={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}
        assert all(digest(root/p)==h for p,h in m['files'].items())
        assets=data['assets'];required={x['assetId'] for kind in ('items','generators','decorations') for x in data[kind]}|{layout['backgroundAssetId'],z['thumbnailAssetId']}
        assert set(assets)==required
        for k,a in assets.items():
            with Image.open(root/a['path']) as im:
                im.load();w,h=im.size
                assert im.format=='PNG' and 1<=w<=4096 and 1<=h<=4096 and abs(w*a['logicalHeight']-h*a['logicalWidth'])<=max(w+a['logicalWidth'],h+a['logicalHeight']),k
                assert im.mode=='RGBA' and im.getchannel('A').getextrema()[0]==0,k
    print(root.name,'passed schemas, exact IDs, every style reachable at its own stage, no ambiguous pairs, footprint and asset checks',flush=True)
    return data
class Planner:
 def __init__(self,d,seed):
    self.d=d;self.random=random.Random(seed);self.items={x['id']:x for x in d['items']};self.gs={x['id']:x for x in d['generators']};self.decs={x['id']:x for x in d['decorations']};self.rewards={x['id']:x for x in d['rewards']}
    self.generators={p['generatorId'] for p in d['board']['initialPlacements'] if 'generatorId' in p};self.inv=collections.Counter(p['itemId'] for p in d['board']['initialPlacements'] if 'itemId' in p);self.capacity=d['board']['width']*d['board']['height']+d['board']['initialStorageSlots']-len(d['board']['blockedCells'])
    self.generated=self.merged=self.recycled=0;self.peak=len(self.generators)+self.inv.total();self.misses=collections.Counter()
    self.rs={i:[r for r in d['recipes'] if any(o['itemId']==i for o in r['outputs'])] for i in self.items}
    self.tags={s:sorted(i for i,v in self.items.items() if s in v['tags']) for s in {t for v in self.items.values() for t in v['tags']}}
 def matches(self,s):return [s['itemId']] if 'itemId' in s else self.tags[s['tag']]
 @lru_cache(maxsize=None)
 def cost(self,i):
    if any(o['itemId']==i for g in self.generators for o in self.gs[g]['outputs']):return 1.25 if self.items[i]['tier']==1 else 1.75
    costs=[]
    for r in self.rs[i]:
        a=sum(s['quantity']*min(self.cost(x) for x in self.matches(s)) for s in r['inputs'])
        w=next(o['weight'] for o in r['outputs'] if o['itemId']==i);costs.append(a*min(sum(o['weight'] for o in r['outputs'])/w,1+r.get('randomProtection',{}).get('guaranteeAfterMisses',100)))
    return min(costs,default=1e9)
 def choose(self,s,locked):
    return min(self.matches(s),key=lambda i:(self.inv[i]<=locked[i],self.cost(i),i))
 def acquire(self,i,locked,depth=0):
    assert depth<20
    while self.inv[i]<=locked[i]:
        gen=next((self.gs[g] for g in sorted(self.generators) if any(o['itemId']==i for o in self.gs[g]['outputs'])),None)
        if gen and not self.rs[i]:
            if self.inv.total()+len(self.generators)>=self.capacity:
                free=[x for x,n in self.inv.items() if n>locked[x]]
                assert free,'all items protected on full board'
                discard=min(free,key=lambda x:(self.cost(x),x));self.inv[discard]-=1;self.recycled+=1
            choice=self.random.choices(gen['outputs'],weights=[o['weight'] for o in gen['outputs']])[0]['itemId'];self.inv[choice]+=1;self.generated+=1
        else:
            r=min(self.rs[i],key=lambda r:sum(s['quantity']*min(self.cost(x) for x in self.matches(s)) for s in r['inputs']))
            reserved=locked.copy(); consume=[]
            for s in r['inputs']:
                for k in range(s['quantity']):
                    x=self.choose(s,reserved);self.acquire(x,reserved,depth+1);reserved[x]+=1;consume.append(x)
            if self.inv[i]>locked[i]:return
            for x in consume:self.inv[x]-=1
            key=(r['id'],i);limit=r.get('randomProtection',{}).get('guaranteeAfterMisses',10**7)
            choice=i if self.misses[key]>=limit else self.random.choices(r['outputs'],weights=[o['weight'] for o in r['outputs']])[0]['itemId']
            self.misses[key]=0 if choice==i else self.misses[key]+1
            self.inv[choice]+=1;self.merged+=1
        self.peak=max(self.peak,self.inv.total()+len(self.generators))
        assert self.generated<20000,'planner did not converge'
 def deliver(self,reqs):
    # v2 incremental construction: each unit can be delivered immediately, no shared credit.
    for s in reqs:
        for _ in range(s['quantity']):
            i=self.choose(s,collections.Counter());self.acquire(i,collections.Counter());self.inv[i]-=1
 def finish(self,route,extras=False):
    for p,which in zip(self.d['projects'],route):
        style=self.decs[p['decorations'][which]];self.deliver(style['requirements'])
        for rid in p['firstCompletionRewards']:
            for a in self.rewards[rid]['actions']:
                if a['type']=='unlockGenerator':
                    self.generators.add(a['generatorId']);self.cost.cache_clear()
                elif a['type']=='addStorageSlots':self.capacity+=a['quantity']
    report=(self.generated,self.merged,self.recycled,self.peak)
    if extras:
        for d in self.d['decorations']:self.deliver(d['requirements'])
        for o in self.d['orders']:self.deliver(o['requirements'])
    self.cost.cache_clear()
    return report
def sim(d,runs,allroutes=False):
    routes=list(itertools.product(*[range(len(p['decorations'])) for p in d['projects']]))
    if not allroutes:routes=[random.Random(seed).choice(routes) for seed in range(runs)]
    out=[Planner(d,seed).finish(route) for seed,route in enumerate(routes)]
    n=len(out);extra=Planner(d,91);extra.finish([0]*len(d['projects']),extras=True)
    result={'routes':n,'generated':{'median':statistics.median(r[0] for r in out),'min':min(r[0] for r in out),'max':max(r[0] for r in out)},'merged':{'median':statistics.median(r[1] for r in out),'min':min(r[1] for r in out),'max':max(r[1] for r in out)},'max_recycled':max(r[2] for r in out),'max_occupancy':max(r[3] for r in out),'every_style_extra_order_delivered_after_completion':True}
    print(json.dumps(result),flush=True);return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('zone',type=Path);p.add_argument('--schemas',required=True,type=Path);p.add_argument('--runs',type=int,default=300);p.add_argument('--all-routes',action='store_true');p.add_argument('--no-art',action='store_true');args=p.parse_args()
 d=check(args.zone,args.schemas,not args.no_art);sim(d,args.runs,args.all_routes)
