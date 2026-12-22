"""Intervals are signed off only when ball comparisons separate strictly."""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Assertions required")
from pathlib import Path
import csv,sys
from flint import arb,ctx
from scipy import stats
import mpmath as mp
ctx.prec=300
mp.mp.dps=62
base=Path(__file__).resolve().parents[1]
def read(key):
    with (base/key).open(newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
    with (base/'results'/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def compare(rows,b):
    def get(k,y='',cond=''):
        a,=[x for x in rows if x['kind']==k and x['outcome']==y and (not cond or x['condition']==cond)]
        return a
    j=get('wilks','joint')
    assert [j[k] for k in ('df1','df2','F','p','lambda','eta_p2')]==['21','84','2.78','0.001','0.22','0.40']
    assert len(b)==7 and len({r['outcome'] for r in b})==7
    for r in b:
        y=r['outcome']
        for k,s,d in [('channel','','3'),('distance','m','1')]:
            a=get(k,y)
            assert (d,'35',r['F'+s],r['p'+s],r['eta'+s])==tuple(a[k] for k in ('df1','df2','F','p','eta_p2'))
        for c in ('4','8','10','12'):
            assert r['m'+c]==get('mean',y,c)['value']
        for s,t in zip(('48','4a','4b','8a','8b','ab'),('8 vs 4','10 vs 4','12 vs 4','10 vs 8','12 vs 8','12 vs 10')):
            assert r['p'+s]==get('posthoc',y,t)['p']
        for k,s in [('pearson12','12'),('pearson_gain','g')]:
            assert [r['r'+s],r['pr'+s]]==[get(k,y)[i] for i in ['r','p']]
    print('Two passes agree on joint tuple and seven sets of two tests, four means, six decision slots and two correlations.')
def ball(x):
    q=Q(x)
    return arb(q.numerator)/q.denominator
def sf(d,v,x):
    return (ball(v)/(v+ball(d)*ball(x))).beta_lower(ball(v)/2,ball(d)/2,regularized=True)
def enclosure(x):
    # Take floors only when the entire enclosing ball has one integer part.
    m=10**32
    a=(x*m).floor().unique_fmpz()
    assert a is not None and arb(a)/m < x < arb(a+1)/m
    return (str(a)+'e-32',str(a+1)+'e-32')
def independent(d,v,x):
    # Integrate the angle density, normalized by a second integral, without beta calls.
    y=mp.mpf(x.numerator)/x.denominator
    t=mp.atan(mp.sqrt(v/(d*y)))
    fn=lambda z:mp.sin(z)**(v-1)*mp.cos(z)**(d-1)
    return mp.quad(fn,[0,t])/mp.quad(fn,[0,mp.pi/2])
def bounds(s,mode):
    unit=Q(1,10**len(s.split('.')[1]))
    return (Q(s),Q(s)+unit) if mode=='truncate' else (Q(s)-unit/2,Q(s)+unit/2)
def eta(x,d,v):return d*x/(d*x+v)
def examine(o,d,v,f,p,e,mode):
    l,h=bounds(f,mode)
    a,b=bounds(e,mode)
    pl,ph=(Q(0),Q(p[1:])) if p.startswith('<') else bounds(p,mode)
    left=max(l,v*a/(d*(1-a)))
    right=min(h,v*b/(d*(1-b)))
    def intersects(r,s):
        if r>=s:return False
        low,up=sf(d,v,s),sf(d,v,r)
        if low < ball(ph) and up > ball(pl):return True
        assert low>ball(ph) or up<ball(pl)
        return False
    return dict(outcome=o,mode=mode,d=d,v=v,F=f,p=p,eta=e,
        eta_center=float(eta(Q(f),d,v)),p_center=float(sf(d,v,Q(f))),
        eta_lo=float(eta(l,d,v)),eta_hi=float(eta(h,d,v)),
        p_lo=float(sf(d,v,h)),p_hi=float(sf(d,v,l)),
        d_lo=v*a/(h*(1-a)),d_hi=v*b/(l*(1-b)),eta_fit=left<right,
        p_fit=intersects(l,h),joint=intersects(left,right))
def main():
    if not __debug__: raise RuntimeError("Assertions required")
    a=read('data/source_A.csv')
    compare(a,read('data/source_B.csv'))
    tests=[]; tails=[]; critical=[]; pear=[]; earlier=[]
    for r in a:
        k=r['kind']
        if k.startswith('pearson'):
            x=abs(Q(r['r']))
            def exact(z):return 1-(35*z-35*z**3+21*z**5-5*z**7)/16
            l,h=exact(x+Q(1,200)),exact(x-Q(1,200))
            pl,ph=bounds(r['p'],'nearest')
            assert max(l,pl)<min(h,ph)
            pear.append(dict(id=r['id'],outcome=r['outcome'],kind=k,r=r['r'],p=r['p'],p_center=float(exact(x)),p_lo=l,p_hi=h,fit=True))
        if k not in ['channel','distance','wilks']:continue
        for d in ([3,4] if k=='channel' else [int(r['df1'])]):
            v=int(r['df2'])
            if k!='wilks':
                for mode in ('nearest','truncate'):
                    res=examine(r['outcome'],d,v,r['F'],r['p'],r['eta_p2'],mode)
                    tests.append(res)
                    if mode=='nearest':assert res['joint']==(d!=3)
            for label,delta in [('center',0),('low',-1),('high',1)]:
                x=Q(r['F'])+Q(delta,200)
                p=sf(d,v,x)
                l,h=enclosure(p)
                z=independent(d,v,x)
                assert mp.mpf(l)<z<mp.mpf(h)
                pp=stats.f.sf(float(x),d,v)
                assert abs(float(p)-pp)<1e-13
                tails.append(dict(id=r['id'],d=d,v=v,location=label,F=x,lower=l,upper=h,angle=mp.nstr(z,42),scipy=pp))
    for d,v in [(1,35),(3,35),(4,35),(21,84),(3,27),(3,26),(3,36)]:
        for level in [Q(1,20),Q(1,100),Q(1,1000)]:
            l,h=Q(0),Q(128)
            for _ in range(55):
                x=(l+h)/2
                if sf(d,v,x)>ball(level):l=x
                else:
                    assert sf(d,v,x)<ball(level)
                    h=x
            assert h-l<Q(1,10**12) and sf(d,v,l)>ball(level)>sf(d,v,h)
            critical.append(dict(d=d,v=v,alpha=level,lower=l,upper=h,estimate=float((l+h)/2)))
    for r in read('data/earlier.csv'):
        earlier.append(dict(year=r['year'],**examine(r['outcome'],int(r['df1']),int(r['df2']),r['F'],r['p'],r['eta'],'nearest')))
    sel=[r for r in tests if r['mode']=='nearest' and r['d']==3]
    lo,hi=max(x['d_lo'] for x in sel)/35,min(x['d_hi'] for x in sel)/35
    assert (lo,hi)==(Q(1000,8751),Q(4200,36613))
    x=Q(813,200); C=x/((x+8)/9)**9
    assert 0<C<1 and C**4<Q(15,2000)
    assert [(d,n) for d in range(1,8) for n in range(1,int(d/lo)+1) if lo<=Q(d,n)<=hi]==[(4,35)]
    print('Common ratio',lo,hi,'numerator at 35',float(lo*35),float(hi*35),'Chernoff cap',float(C**4))
    for n,rr in [('compatibility',tests),('tails',tails),('critical',critical),('pearson',pear),('earlier',earlier)]:
        save(n+'.csv',rr)
        print(n,len(rr))
    print('Every fixed-input ball lies strictly inside its 1e-32 bracket. Angle quadrature agrees.')
if __name__=='__main__':main()

