#!/usr/bin/env python3
"""Author Willowbrook Farm's declarative definitions and pack validated assets.
Art is original generated art exported as independent PNG sprites; see the zone report.
This maintains the authored data; do not change published construction requirements or IDs.
"""
from pathlib import Path
import json, hashlib, zipfile
import uuid
R=Path(__file__).resolve().parents[1]
Z=R/'zones/willowbrook-farm'
ZID='39c1af87-c50a-43a2-a9b5-ba4bbbc071ba'
def write(n,o): (Z/n).parent.mkdir(exist_ok=True,parents=True);(Z/n).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def item(i,n,t,tags=()):
    N[i]=n
    items.append(dict(id=i,nameKey=i,assetId=i,category=i.split('.')[0],tier=t,discoverable=True,recyclable=True,tags=list(tags)))
def gen(i,n,base,second):
    N[i]=n; gens.append(dict(id=i,nameKey=i,assetId=i,movable=True,outputs=[dict(itemId=base,weight=80),dict(itemId=second,weight=20)]))
def req(i,q=1):
    return {('tag' if i.startswith('@') else 'itemId'):i.lstrip('@'),'quantity':q}
def recipe(id,ins,outs,protect=None):
    o=dict(id='merge.'+id,inputs=[req(i,q) for i,q in ins],outputs=[dict(itemId=i,weight=w) for i,w in outs])
    if protect: o['randomProtection']=dict(mode='activeOrderTarget',guaranteeAfterMisses=protect)
    recipes.append(o)
def upgrade(a,b):recipe(b,[(a,2)],[(b,1)])
N={};items=[];gens=[];recipes=[];projects=[];decs=[];rewards=[];orders=[];challenges=[]
# Orchard: new tree-fruit line.
item('orchard.pips','Fruit pips',1); item('orchard.sapling','Fruit sapling',2);upgrade('orchard.pips','orchard.sapling')
for k,n in [('apple','Apple'),('pear','Pear'),('plum','Plums')]:
    a='orchard.'+k;item(a,n,3,['fruit']);item(a+'-basket',n+' basket',4,['fruit-basket']);item(a+'-crate',n+' crate',5,['fruit-crate']);upgrade(a,a+'-basket');upgrade(a+'-basket',a+'-crate')
recipe('orchard.harvest',[('orchard.sapling',2)],[(f'orchard.{k}',w) for k,w in [('apple',45),('pear',35),('plum',20)]],4)
gen('generator.orchard','Orchard seedbox','orchard.pips','orchard.sapling')
# Renewable timber line.
for j,(k,n) in enumerate([('twigs','Bundle of twigs'),('logs','Cut logs'),('planks','Sawn planks'),('frame','Timber frame'),('kit','Construction kit')],1):
    item('timber.'+k,n,j)
    if j>1:upgrade(items[-2]['id'],'timber.'+k)
gen('generator.timber','Timber supplies','timber.twigs','timber.logs')
# Cereal crops.
item('grain.seed','Grain seed',1);item('grain.sprout','Grain sprouts',2);upgrade('grain.seed','grain.sprout')
for k,label,bunch,crate in [('wheat','Wheat head','Wheat sheaf','Wheat sack'),('corn','Corn cob','Corn basket','Corn crate')]:
    a='grain.'+k;item(a,label,3,['grain-crop']);item(a+'-bundle',bunch,4,['grain-bundle']);item(a+'-crate',crate,5,['grain-crate']);upgrade(a,a+'-bundle');upgrade(a+'-bundle',a+'-crate')
recipe('grain.harvest',[('grain.sprout',2)],[('grain.wheat',55),('grain.corn',45)],3)
gen('generator.grain','Grain basket','grain.seed','grain.sprout')
# Dairy line: a branching processing chain, no waiting or animal-care timers.
item('dairy.pail','Milk pail',1);item('dairy.jug','Milk jug',2);upgrade('dairy.pail','dairy.jug')
for k,l1,l2,l3 in [('butter','Butter pat','Butter crock','Butter crate'),('cheese','Cheese wedge','Cheese wheel','Cheese crate')]:
    a='dairy.'+k;item(a,l1,3,['dairy-product']);item(a+'-bundle',l2,4,['dairy-bundle']);item(a+'-crate',l3,5,['dairy-crate']);upgrade(a,a+'-bundle');upgrade(a+'-bundle',a+'-crate')
recipe('dairy.process',[('dairy.jug',2)],[('dairy.butter',55),('dairy.cheese',45)],3)
gen('generator.dairy','Dairy supplies','dairy.pail','dairy.jug')
# Cross-chain craftsmanship, distinct pairs.
for k,n,ins,t in [
 ('fence','Farm fence',[('timber.planks',1),('grain.wheat-bundle',1)],4),
 ('pie','Fruit pie',[('@fruit-basket',1),('grain.wheat-bundle',1)],5),
 ('cornbread','Cornbread',[('grain.corn-bundle',1),('dairy.butter',1)],5),
 ('hamper','Market hamper',[('@fruit-basket',1),('dairy.cheese-bundle',1)],5)]:
    item('crafted.'+k,n,t);recipe('crafted.'+k,ins,[('crafted.'+k,1)])
def reward(k,*actions):
    id='reward.'+k;rewards.append(dict(id=id,actions=list(actions)));return id
def unlock(g):return dict(type='unlockGenerator',generatorId='generator.'+g)
def storage(n):return dict(type='addStorageSlots',quantity=n)
rwood=reward('timber',unlock('timber'));rgrain=reward('grain',unlock('grain'));rstore=reward('storage',storage(6))
rdairy=reward('dairy',unlock('dairy'),storage(4))
def project(k,n,styles,prereq=None,rew=()):
    pid='project.'+k;N[pid]=n;styleids=[]
    for suffix,label,requirements in styles:
        id='decor.'+k+'.'+suffix;N[id]=label;styleids.append(id)
        decs.append(dict(id=id,nameKey=id,assetId=id,placementType='fixedSlot',unlockPolicy='permanent',requirements=[req(a,q) for a,q in requirements],prerequisites=[]))
    projects.append(dict(id=pid,nameKey=pid,slotId='slot.'+k,prerequisites=['project.'+prereq] if prereq else [],decorations=styleids,firstCompletionRewards=list(rew),renovationAllowed=True))
project('orchard','Plant the orchard',[
 ('apple','Apple orchard',[('orchard.apple-basket',1),('orchard.sapling',1)]),
 ('pear','Pear orchard',[('orchard.pear-basket',1),('orchard.sapling',1)]),
 ('plum','Plum orchard',[('orchard.plum-basket',1),('orchard.sapling',1)])],rew=[rwood])
project('workshop','Build a timber workshop',[
 ('yard','Rustic lumber yard',[('timber.planks',2),('timber.logs',1)]),
 ('carpentry','Red carpentry shop',[('timber.frame',1),('timber.twigs',1)]),
 ('sawmill','Stone sawmill',[('timber.frame',1),('@fruit',1)])],'orchard',[rgrain])
project('fields','Sow the fields',[
 ('wheat','Golden wheat field',[('grain.wheat-bundle',1),('timber.planks',1)]),
 ('corn','Sweet corn field',[('grain.corn-bundle',1),('timber.planks',1)]),
 ('mixed','Mixed harvest field',[('@grain-bundle',2),('timber.logs',1)])],'workshop',[rstore])
project('barn','Raise a barn',[
 ('red','Classic red barn',[('timber.kit',1),('@grain-bundle',1)]),
 ('timber','Timber barn',[('timber.frame',2),('@fruit-basket',1)]),
 ('stone','Stone barn',[('timber.kit',1),('crafted.fence',1)])],'fields',[rdairy])
project('dairy','Open the dairy',[
 ('cottage','Blue-roof dairy cottage',[('dairy.cheese-bundle',1),('timber.frame',1)]),
 ('shed','Rustic dairy shed',[('dairy.butter-bundle',1),('timber.frame',1)]),
 ('stone','Whitewashed dairy',[('@dairy-bundle',2),('timber.planks',1)])],'barn')
project('mill','Build a mill',[
 ('stone','Stone windmill',[('grain.wheat-crate',1),('timber.frame',1)]),
 ('red','Red windmill',[('grain.corn-crate',1),('timber.frame',1)]),
 ('water','Waterwheel mill',[('@grain-crate',1),('timber.kit',1)])],'dairy')
project('bakery','Open a farm bakery',[
 ('brick','Brick bakery',[('crafted.pie',1),('timber.frame',1)]),
 ('thatched','Thatched bakehouse',[('crafted.cornbread',1),('timber.frame',1)]),
 ('cottage','Cottage bakery',[('crafted.pie',1),('crafted.cornbread',1),('timber.planks',1)])],'mill')
project('market','Open the farmers market',[
 ('pavilion','Red market pavilion',[('timber.kit',1),('crafted.hamper',1),('@grain-bundle',1)]),
 ('stalls','Canvas market stalls',[('timber.frame',1),('crafted.hamper',1),('@fruit-crate',1)]),
 ('hall','Stone market hall',[('timber.kit',1),('crafted.hamper',1),('@dairy-bundle',1)])],'bakery')
for k,label,w,h,rs,mirror in [
 ('bench','Farm bench',2,1,[('timber.planks',1),('timber.logs',1)],True),
 ('well','Wishing well',2,2,[('timber.frame',1),('timber.planks',1)],True),
 ('hay','Hay bale stack',1,1,[('grain.wheat-bundle',1)],True),
 ('scarecrow','Scarecrow',1,1,[('timber.logs',1),('grain.wheat',1)],True),
 ('cart','Apple cart',2,1,[('@fruit-basket',1),('timber.planks',1)],True),
 ('coop','Henhouse',2,2,[('timber.frame',1),('crafted.fence',1)],True),
 ('barrel','Sunflower barrel',1,1,[('timber.logs',1),('orchard.sapling',1)],True),
 ('fence','Farm fence segment',2,1,[('crafted.fence',1)],True),
 ('trough','Stone trough',2,1,[('timber.planks',2)],True),
 ('wheel','Wagon wheel',1,1,[('timber.planks',1)],True),
 ('picnic','Farm picnic table',2,2,[('crafted.pie',1),('timber.planks',1)],True),
 ('beehive','Beehive',1,1,[('timber.planks',1),('@fruit',1)],True),
]:
    id='decor.extra.'+k;N[id]=label
    # Square footprints and mirror-safe art only; no lettering or asymmetric ground-contact rectangle.
    dec=dict(id=id,nameKey=id,assetId=id,placementType='freePlacement',unlockPolicy='perInstance',footprint=dict(width=w,height=h),requirements=[req(a,q) for a,q in rs],prerequisites=['project.dairy'])
    if w==h and k in {'well','hay','scarecrow','barrel','wheel','beehive'}:dec['allowMirror']=True
    if k=='picnic':dec['prerequisites']=['project.bakery']
    decs.append(dec)
for k,label,prereqs,weight,reqs,pts in [
 ('fruit','Fruit delivery','workshop',5,[('@fruit-basket',2)],60),
 ('timber','Timber delivery','fields',4,[('timber.frame',1),('timber.planks',1)],80),
 ('harvest','Harvest shipment','fields',4,[('@grain-crate',1),('@grain-bundle',1)],100),
 ('dairy','Dairy delivery','dairy',3,[('@dairy-bundle',2)],90),
 ('bakery','Bake sale','bakery',3,[('crafted.pie',1),('crafted.cornbread',1)],150),
 ('market','Market day','market',2,[('crafted.hamper',1),('@fruit-crate',1)],175),
 ('farm','Farm feast','market',2,[('crafted.pie',1),('crafted.hamper',1),('@grain-bundle',1)],200),
]:
    id='order.'+k;N[id]=label
    rr=reward('order-'+k,dict(type='awardPoints',quantity=pts))
    orders.append(dict(id=id,nameKey=id,repeatable=True,weight=weight,requirements=[req(a,q) for a,q in reqs],prerequisites=['project.'+prereqs],rewardIds=[rr]))
def challenge(k,n,c):
    id='challenge.'+k;N[id]=n;challenges.append(dict(id=id,nameKey=id,condition=c,rewardIds=[]))
def discovery(ids):return dict(type='itemsDiscovered',itemIds=ids,target=len(ids))
def count(stat,t,filter=None):return dict(type='counter',statistic=stat,target=t,**({'filterId':filter} if filter else {}))
challenge('fruit','Discover all orchard fruits',discovery(['orchard.apple','orchard.pear','orchard.plum']))
challenge('grain','Discover both grain harvests',discovery(['grain.wheat','grain.corn']))
challenge('dairy','Discover butter and cheese',discovery(['dairy.butter','dairy.cheese']))
challenge('craft','Discover all four crafted goods',discovery([i['id'] for i in items if i['category']=='crafted']))
challenge('builder','Complete all eight farm projects',count('projectsCompleted',8))
challenge('decorator','Place 15 farm decorations',count('decorationsPlaced',15))
challenge('orders','Complete 30 farm orders',count('ordersCompleted',30))
challenge('market','Earn 1,500 lifetime farm points',count('pointsEarned',1500))
challenge('orchard','Discover all fruit crates',discovery([i['id'] for i in items if 'fruit-crate' in i['tags']]))
challenge('collection','Discover every farm item',discovery([i['id'] for i in items]))
N['zone.willowbrook-farm']='Willowbrook Farm';N['zone.willowbrook-farm-description']='Grow orchards and grain, raise a barn, bake farm treats and bring a bustling farmers market to life.'
slots=[('orchard',1,1,6,5),('workshop',8,1,6,5),('fields',15,1,7,5),('barn',1,8,6,5),('dairy',8,8,6,5),('mill',15,8,7,5),('bakery',3,15,6,5),('market',13,15,8,5)]
layout=dict(projection='isometric',width=24,height=24,tileWidth=128,tileHeight=64,backgroundAssetId='world.terrain',slots=[dict(id='slot.'+k,x=x,y=y,width=w,height=h) for k,x,y,w,h in slots],freeDecorationAreas=[dict(x=x,y=y,width=w,height=h) for x,y,w,h in [(1,6,22,2),(1,13,22,2),(1,21,22,2),(10,15,2,5)]])
board=dict(width=6,height=6,initialStorageSlots=0,allowRecycling=True,blockedCells=[],initialPlacements=[dict(x=0,y=0,generatorId='generator.orchard'),dict(x=2,y=2,itemId='orchard.pips'),dict(x=3,y=2,itemId='orchard.pips'),dict(x=2,y=3,itemId='orchard.sapling')])
zone=dict(nameKey='zone.willowbrook-farm',descriptionKey='zone.willowbrook-farm-description',thumbnailAssetId='world.preview',completionProjectIds=[p['id'] for p in projects])
for n,o in [('zone',zone),('board',board),('items',items),('generators',gens),('recipes',recipes),('projects',projects),('decorations',decs),('orders',orders),('challenges',challenges),('rewards',rewards),('layout',layout),('localization/en-US',N)]:write(n+'.json',o)
print(f'{len(items)} items, {len(gens)} generators, {len(recipes)} recipes, {len(projects)} projects, {len(decs)} decorations, {len(orders)} orders, {len(challenges)} challenges')
