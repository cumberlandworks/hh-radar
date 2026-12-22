"""fix41: Chrome retry lists. A = sampled windows the web pass could not settle; B = the other watchlist items."""
import json
V={v['id']:v for v in json.load(open('../../venues.json'))['venues']}
tried={}
for g in('s1-sample','s2-sample','w1-watch','w2-watch'):
    for v in json.load(open(f'research/recheck/results/{g}.json'))['venues']:
        for w in v['windows']: tried[(v['id'],w['index'])]=dict(result=w['result'],tried=w.get('tried'),source_opened=w.get('source_opened'))
A={'nv-bavarian-bierhaus-121':([0],'Read the venue specials page (script-rendered) https://bavarianbierhaus.com/nashville-opry-mills-bavarian-bierhaus-happy-hours-specials'),
'nv-the-cheesecake-factory-opry-mills-253':([0],'Read the script-built menu https://menu.thecheesecakefactory.com/tn/opry-mills-220/happy-hour/ and compare every price'),
'ik-13114':([0],'Site refuses fetches. HOURS too, from the venue site.'),
'nv-p-f-changs-439':([0],'Days and times for the Cool Springs location: https://locations.pfchangs.com/us/tn/franklin/439-cool-springs-blvd/9914-cool-springs.html . HOURS too.'),
'ik-9475':([0,1,2],'The source is the Google listing\'s "Happy hours" rows: search Google for the venue and read them for each normal day (Dec 24-25 rows are holiday rows). Also open https://www.opentable.com/r/brugada-kitchen-and-bar-nashville and report any happy hour there in `answer`.'),
'ik-13745':([0],'GONE CHECK: the happy-hour page was a placeholder. Look at the live site (home, happy hour, menu, drinks) and its Instagram/Facebook for a current happy hour. gone only if a real current menu/page shows none; else couldnt_load.'),
'ik-17673':([0],'Only a 2022 article supports it. Read twotenjack.com (script-rendered; Nashville menus, happy hour).'),
'ik-12246':(None,'CONFLICT: the home banner advertises only 2-for-1 mimosas on weekends. Read the venue\'s menus/specials (images too) for each window listed.'),
'ik-12184':([0],'Open https://blacktap.com/best-happy-hour/east-nashville-tn/ and the Nashville location page: which days/times/deals does the venue post for Nashville?')}
B={'ik-9315':(None,'Site refuses fetches. HOURS too.'),'ik-9316':(None,'Site refuses fetches; also https://www.mstreetnashville.com/moto . HOURS too.'),
'ik-9314':([],'HOURS only, venue site.'),'ik-9318':([],'HOURS only, venue site.'),'ik-15771':([],'HOURS only, venue site.'),
'nv-sedona-taphouse-1120':([],'HOURS only, venue site.'),'ik-6336':([],'HOURS only, venue location page.'),
'ik-2613':(None,'Site refuses fetches. HOURS too.'),'ik-12668':(None,'Site refuses fetches: https://www.mockingbirdnashville.com/menus/happy-hour-ordering . HOURS too.'),
'nv-mojos-tacos-230':(None,'Deals and prices from the drink menu (happy hour section) for the Franklin Road location if the menu has a location picker.'),
'nv-cheba-hut-donelson-329':(None,'Hut page https://www.chebahut.com/locations/nashville-donelson/ : happy hour and HOURS.'),
'ik-14558':(None,'Site refuses fetches: home, menus, https://chauhannashville.com/menus/happy-hour/ . Is the happy hour current? HOURS too.'),
'ik-14947':(None,'Read https://jojosfishhouse.com/murfreesboro-middle-tennessee-jojo-s-fish-house-happy-hours-specials (dated entries, script-rendered): the current week\'s happy hours with days, times, deals. HOURS from the site.'),
'ik-18632':(None,'Site refuses fetches: menu page, lunch section. HOURS too.'),
'ik-14440':([3],'Is the $55 Bottoms Up Brunch (Sat-Sun 10-2) still posted (venue site, OpenTable)?'),
'nv-ramones-oyster-bar-and-citrus-club-625':(None,'CONFLICT: https://www.mercadobtown.com/happy-hour read today as Mon-Thu 5-6pm with no Saturday; an older copy said Mon-Thu 4-6 and Sat 1-4. What does the live page show?'),
'ik-11237':None}
del B['ik-11237']
def mk(D,p):
    out=[]
    for i,(ix,t) in D.items():
        v=V[i]; ix=range(len(v['windows'])) if ix is None else ix
        out.append({'id':i,'name':v['name'],'address':v['address'],'city':v['city'],'official_site':v.get('official_site'),'hours':v.get('hours'),'tasks':t,
          'windows':[dict({k:v['windows'][n].get(k) for k in('kind','days','start','end','area','deals')},index=n,**{k:x for k,x in tried.get((i,n),{}).items() if k=='tried' and x}) for n in ix]})
    json.dump({'items':out},open(p,'w'),indent=1,ensure_ascii=False);print(p,len(out),sum(len(o['windows'])for o in out))
mk(A,'research/recheck/chrome-todo-A.json')
mk(B,'research/recheck/chrome-todo-B.json')
