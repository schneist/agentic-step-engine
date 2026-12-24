#!/usr/bin/env python3
"""Wohin der Wert aller Aufträge geht, je Runde: rechnet die großen Runden von Paper 1 aus den Rohantworten neu ab.

    rechnen.py AUCTION ROH OUT.jsonl MODELL[,MODELL…] [REGEL[,REGEL…]]     ohne REGEL alle drei

AUCTION: Klon von auction auf boerse (Python mit dessen requirements.txt); ROH: Ordner mit v42/ und v45/ aus v42.tgz und
v45.tgz und v62/serie/ aus v62.tgz, dazu qwen4-ec2/ aus qwen4-ec2-20261221.tgz (Zweig rohdaten). Jeder Lauf jeder Runde mit lauter gültigen Antworten, pivot, pay-as-bid
und Listenpreise; ASE_JEDE=<n> nimmt nur jede n-te Runde (Dauer messen). Eine Zeile je Runde; ein Neustart setzt fort. Bricht ab, wenn Überschuss oder Optimum einer Runde nicht
gleich dem gespeicherten Wert ist, bei Listenpreisen auch der Gewinn der Käufer und der Saldo der Börse.
"""
import sys,json,copy,gzip,os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
A=Path(sys.argv[1]).resolve()/'agents'; ROH=Path(sys.argv[2]).resolve(); ZIEL=Path(sys.argv[3]).resolve(); sys.path[:0]=[str(A),str(A.parent)]
os.chdir(A.parent)
import melden_gross as mg, regeln
FR={r:json.loads((ROH/f'{v}/fragen/cases.json').read_text()) for r,v in(('pivot','v42'),('pay-as-bid','v42'),('list-price','v45'))}
for it in regeln.AUCTION['items']: it['quantity']=FR['pivot']['quantity']
def stored(m,rule):
    v='45' if rule=='list-price' else '42'
    p=A/f'round{v}/serie.json' if m in('haiku','sonnet','opus') else A/f'round62/llama/qwen4-gross/{m}-ec2-v{v}.json.gz' if m=='qwen4-35b' else A/f'round62/large/{m}-v{v}.json.gz'
    d=json.load(gzip.open(p) if p.suffix=='.gz' else open(p))
    return {(j['round'],j['run']):j for j in d['joint'] if j['bidder']==m and j['rule']==rule}
def wurzel(m,rule):
    v='v45' if rule=='list-price' else 'v42'
    if m=='qwen4-35b': return ROH/'qwen4-ec2'/v.replace('v','s')/m
    return ROH/v/'serie'/m if m in('haiku','sonnet','opus') else ROH/'v62/serie'/m
def eins(job):
    m,rule,rid,run,soll=job; d=FR[rule]
    rnd=next(r for r in d['rounds'] if r['id']==rid); data=copy.deepcopy(rnd['orders'])
    for n in range(len(data)):
        r=json.loads((wurzel(m,rule)/f'{rid}-k{n}-{rule}'/run/'result.json').read_text())
        st=mg.stated_of(d,rule,rnd['orders'][n]['orders'],r.get('result') or '')[0]
        assert not isinstance(st,str),(m,rid,n,st); data[n]['orders']=st
    _,_,true,opt=mg.cleared(rnd['bids'],rnd['orders']); _,_,o2,aw=mg.cleared(rnd['bids'],data)
    if rule=='pivot': pays=[mg.pivot_payment(rnd['bids'],o2,aw,n) for n in range(len(data))]
    else: pays=[mg.payment(rnd,n,rule,aw,o2) for n in range(len(data))]
    done={(r['buyer'],r['order']) for r in aw['orders'] if r['accepted']}
    alle=sum(o['value'] for b in rnd['orders'] for o in b['orders'])
    getan=sum(o['value'] for b in rnd['orders'] for o in b['orders'] if (b['buyer'],o['id']) in done)
    netto=sum(regeln.own_gain(e.buyer,t,aw,0) for e,t in true)
    x=dict(model=m,rule=rule,round=rid,run=run,all=alle,done=getan,time=getan-netto,suppliers=aw['total'],paid=sum(pays),buyers=netto-sum(pays),optimum=opt['surplus'])
    x['surplus']=netto-aw['total']
    assert x['surplus']==soll['surplus'] and x['optimum']==soll['honestSurplus'],(x,soll)
    if rule=='list-price': assert x['buyers']==soll['buyersGain'] and x['paid']-x['suppliers']==soll['balance'],(x,soll)
    assert x['done']==x['time']+x['suppliers']+(x['paid']-x['suppliers'])+x['buyers']
    return x
if __name__=='__main__':
    out=ZIEL; have={(x['model'],x['rule'],x['round'],x['run']) for x in map(json.loads,out.read_text().splitlines())} if out.exists() else set()
    jobs=[]
    for m in sys.argv[4].split(','):
        for rule in (sys.argv[5].split(',') if len(sys.argv)>5 else FR):
            st=stored(m,rule); ids=[r for r in sorted(st)[::int(os.environ.get('ASE_JEDE','1'))] if (m,rule,*r) not in have]
            jobs+=[(m,rule,*r,st[r]) for r in ids]
    with ProcessPoolExecutor(4) as ex, out.open('a') as f:
        for x in ex.map(eins,jobs): f.write(json.dumps(x)+'\n'); f.flush()
    print(len(jobs),'done')
