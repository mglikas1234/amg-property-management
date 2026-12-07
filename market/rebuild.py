"""Monthly refresh of AMG market data.
Input : market/collect/<Area>.json  ->  {"ab":[{"r":4.9,"v":120,"p":180},...], "bk":[{"r":9.1,"v":45,"p":210},...]}
        (r = rating, v = number of reviews, p = price for 2 nights in EUR; one entry per listing with a rating)
        Areas without a new file keep last month's numbers (market/md.json).
Output: market/md.json, market/rs.json, and the market data inside apps/index.html and console/index.html.
Run from the repository root:  python3 market/rebuild.py
"""
import json, os, glob, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
CENTRAL = ['Plaka','Monastiraki-Psyrri','Thiseio','Syntagma','Makrygianni-Acropoli','Koukaki','Petralona','Gazi-Kerameikos','Metaxourgeio','Omonia','Exarchia','Neapoli','Kolonaki','Pangrati','Mets','Ampelokipoi','Kypseli','Pedion Areos-Gyzi','Patisia','Sepolia-Kolonos','Galatsi','Zografou','Vyronas','Kaisariani','Dafni-Ymittos','Ilioupoli']
SEC = {a: 'C' for a in CENTRAL}
NORTH = ['Kifisia','Ekali','Nea Erythraia','Marousi','Melissia','Vrilissia','Chalandri','Psychiko','Filothei','Agia Paraskevi','Penteli','Dionysos']
SOUTH = ['Palaio Faliro','Kallithea','Nea Smyrni','Alimos','Elliniko-Argyroupoli','Glyfada','Voula','Vouliagmeni','Vari-Varkiza']
WEST = ['Peristeri','Egaleo','Chaidari','Petroupoli','Ilion','Agia Varvara']
EAST = ['Gerakas','Pallini','Glyka Nera','Paiania','Spata','Rafina','Artemida','Koropi','Markopoulo','Porto Rafti']
for a in NORTH: SEC[a] = 'N'
for a in SOUTH: SEC[a] = 'S'
for a in WEST: SEC[a] = 'W'
for a in EAST: SEC[a] = 'E'
EL = {'Kolonaki':'Κολωνάκι','Plaka':'Πλάκα','Monastiraki-Psyrri':'Μοναστηράκι-Ψυρρή','Thiseio':'Θησείο','Syntagma':'Σύνταγμα','Makrygianni-Acropoli':'Μακρυγιάννη-Ακρόπολη','Koukaki':'Κουκάκι','Petralona':'Πετράλωνα','Gazi-Kerameikos':'Γκάζι-Κεραμεικός','Metaxourgeio':'Μεταξουργείο','Omonia':'Ομόνοια','Exarchia':'Εξάρχεια','Neapoli':'Νεάπολη','Pangrati':'Παγκράτι','Mets':'Μετς','Ampelokipoi':'Αμπελόκηποι','Kypseli':'Κυψέλη','Pedion Areos-Gyzi':'Πεδίον Άρεως-Γκύζη','Patisia':'Πατήσια','Sepolia-Kolonos':'Σεπόλια-Κολωνός','Galatsi':'Γαλάτσι','Zografou':'Ζωγράφου','Vyronas':'Βύρωνας','Kaisariani':'Καισαριανή','Dafni-Ymittos':'Δάφνη-Υμηττός','Ilioupoli':'Ηλιούπολη','Kifisia':'Κηφισιά','Ekali':'Εκάλη','Nea Erythraia':'Νέα Ερυθραία','Marousi':'Μαρούσι','Melissia':'Μελίσσια','Vrilissia':'Βριλήσσια','Chalandri':'Χαλάνδρι','Psychiko':'Ψυχικό','Filothei':'Φιλοθέη','Agia Paraskevi':'Αγία Παρασκευή','Penteli':'Πεντέλη','Dionysos':'Διόνυσος',
 'Palaio Faliro':'Παλαιό Φάληρο','Kallithea':'Καλλιθέα','Nea Smyrni':'Νέα Σμύρνη','Alimos':'Άλιμος','Elliniko-Argyroupoli':'Ελληνικό-Αργυρούπολη','Glyfada':'Γλυφάδα','Voula':'Βούλα','Vouliagmeni':'Βουλιαγμένη','Vari-Varkiza':'Βάρη-Βάρκιζα',
 'Peristeri':'Περιστέρι','Egaleo':'Αιγάλεω','Chaidari':'Χαϊδάρι','Petroupoli':'Πετρούπολη','Ilion':'Ίλιον','Agia Varvara':'Αγία Βαρβάρα',
 'Gerakas':'Γέρακας','Pallini':'Παλλήνη','Glyka Nera':'Γλυκά Νερά','Paiania':'Παιανία','Spata':'Σπάτα','Rafina':'Ραφήνα','Artemida':'Αρτέμιδα','Koropi':'Κορωπί','Markopoulo':'Μαρκόπουλο','Porto Rafti':'Πόρτο Ράφτη'}

md = json.load(open(P('market','md.json'), encoding='utf-8'))
gg = json.load(open(P('market','gg.json'), encoding='utf-8'))
updated = []
for f in glob.glob(P('market','collect','*.json')):
    a = os.path.splitext(os.path.basename(f))[0]
    if a not in SEC: print('unknown area', a); continue
    d = json.load(open(f, encoding='utf-8'))
    m = {'s': SEC[a], 'el': EL[a]}
    for key in ('ab','bk'):
        rows = [x for x in d.get(key, []) if x.get('r')]
        if not rows: continue
        m[key] = {'r':[round(float(x['r']),2) for x in rows], 'v':[int(x['v']) for x in rows if x.get('v')], 'p':[int(x['p']) for x in rows if x.get('p') and int(x['p'])<=3000]}
    if 'ab' in m or 'bk' in m:
        for key in ('ab','bk'):
            if key not in m and key in md.get(a, {}): m[key] = md[a][key]
        md[a] = m; updated.append(a)
json.dump(md, open(P('market','md.json'),'w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
def q(v,p):
    if not v: return None
    s=sorted(v); i=(len(s)-1)*p; lo=int(i); hi=min(lo+1,len(s)-1); return s[lo]+(s[hi]-s[lo])*(i-lo)
BINS={'ab':[4.95,4.9,4.8,4.6,0],'bk':[9.5,9.0,8.5,8.0,0]}
def stats(names,key):
    r=[x for a in names for x in md[a].get(key,{}).get('r',[])]
    if not r: return None
    p=[x for a in names for x in md[a].get(key,{}).get('p',[])]
    v=[x for a in names for x in md[a].get(key,{}).get('v',[])]
    b=BINS[key]
    R=lambda x,n=2: None if x is None else round(x,n)
    return {'n':len(r),'avg':R(sum(r)/len(r),3),'med':R(q(r,.5)),'top25':R(q(r,.75)),'top10':R(q(r,.9)),
      'rev':R(q(v,.5),0) if v else None,'p25':R(q(p,.25),0),'pm':R(q(p,.5),0),'p75':R(q(p,.75),0),
      'qs':[R(q(r,i/20),2) for i in range(21)],'pq':[R(q(p,i/20),0) for i in range(21)] if p else None,'vq':[R(q(v,i/20),0) for i in range(21)] if v else None,'dist':[sum(1 for x in r if x>=b[i] and x<(b[i-1] if i else 99)) for i in range(5)]}
secs={}
for a,d in md.items(): secs.setdefault(d['s'],[]).append(a)
out={'areas':{},'sec':{},'att':{}}
for a,d in md.items():
    out['areas'][a]={'s':d['s'],'el':d['el'],'ab':stats([a],'ab'),'bk':stats([a],'bk'),'gg':gg.get(a)}
for s,names in secs.items():
    out['sec'][s]={'ab':stats(names,'ab'),'bk':stats(names,'bk'),'areas':len(names)}
alln=list(md)
out['att']={'ab':stats(alln,'ab'),'bk':stats(alln,'bk'),'areas':len(alln)}
# rank of each area within its sector and Attica by listing count and median price
for k in ('ab','bk'):
    for scope,names_of in (('rs',lambda a:secs[md[a]['s']]),('ra',lambda a:alln)):
        for a in alln:
            names=[x for x in names_of(a) if out['areas'][x][k]]
            me=out['areas'][a][k]
            if not me: continue
            by_n=sorted(names,key=lambda x:-out['areas'][x][k]['n'])
            by_p=sorted(names,key=lambda x:-(out['areas'][x][k]['pm'] or 0))
            by_r=sorted(names,key=lambda x:-out['areas'][x][k]['avg'])
            me[scope]=[by_n.index(a)+1,by_p.index(a)+1,by_r.index(a)+1,len(names)]

out['asof'] = datetime.date.today().isoformat()
js = json.dumps(out, ensure_ascii=False, separators=(',',':'))
open(P('market','rs.json'),'w',encoding='utf-8').write(js)

def inject(path):
    s = open(path, encoding='utf-8').read()
    i = s.index('let RS=') + 7; d = 0; k = i
    while True:
        ch = s[k]
        if ch == '{': d += 1
        elif ch == '}':
            d -= 1
            if d == 0: break
        elif ch == '"':
            k += 1
            while s[k] != '"':
                if s[k] == '\\': k += 1
                k += 1
        k += 1
    open(path, 'w', encoding='utf-8').write(s[:i] + js + s[k+1:])
for f in ('apps/index.html', 'console/index.html'):
    inject(P(f))
print('updated areas:', len(updated), '| listings: Airbnb', out['att']['ab']['n'], 'Booking', out['att']['bk']['n'])
