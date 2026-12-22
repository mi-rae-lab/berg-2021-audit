"""Sensitivity on printed scales. No participant records are generated."""
from audit import read,save
from scipy.stats import t,ncf,f
from scipy.optimize import brentq
from itertools import product
from fractions import Fraction as Q
import math
def maxvar(intervals,lower,upper):
    # A convex function on a sliced box reaches a maximum at a vertex.
    # At most one free coordinate can remain at a vertex.
    best=Q(0)
    for j,(a,b) in enumerate(intervals):
        for c in product(*(intervals[:j]+intervals[j+1:])):
            s=sum(c)
            for y in (max(a,10*lower-s),min(b,10*upper-s)):
                if a<=y<=b and 10*lower<=s+y<=10*upper:
                    best=max(best,(sum(z*z for z in c)+y*y-Q((s+y)**2,10))/9)
    return best
def main():
    rows=read('data/source_B.csv')
    margins={'cnc':[7.4,10],'quiet':[9,10],'noise':[4.9,10],'vowels':[10]}
    gains={'cnc':(5,20,40),'quiet':(5,12,36),'noise':(4,17,25),'vowels':(6,13,31)}
    paired=[];power=[];box=[];models=[];means=[]
    for r in rows:
        o=r['outcome']
        for k1,k2,key in [(8,10,'p8a'),(8,12,'p8b'),(10,12,'pab')]:
            x=Q(r['m'+str(k2)])-Q(r['m'+str(k1)])
            h=Q('0.1') if o.endswith('sq') else Q(1)
            means.append(dict(outcome=o,from_channels=k1,to_channels=k2,difference=float(x),unit='rating' if o.endswith('sq') else 'percentage points',lo=float(x-h),hi=float(x+h),reported_p=r[key] or 'NS, unspecified'))
            for margin in margins.get(o,[]):
                for sd in [5,10,15,20,25,30]:
                    d=float(x)
                    se=sd/math.sqrt(10)
                    radius=t.ppf(.95,9)*se
                    rad95=t.ppf(.975,9)*se
                    paired.append(dict(outcome=o,k1=k1,k2=k2,d=d,margin=margin,assumed_sd=sd,
                        low95=d-rad95,high95=d+rad95,low90=d-radius,high90=d+radius,
                        paired_p=2*t.sf(abs(d)/se,9),TOST=abs(d)+radius<margin,lower_map_noninferior=d+radius<margin))
        if o in gains:
            k,lo,hi=gains[o]
            x=int(r['m12'])-int(r['m8'])
            for widen in [0,1]:
                # Allow the threshold groups and extrema to move in the conservative direction.
                # The two reported losses are treated as 12-vs-8 here, separately flagged.
                cells=[(lo-widen,hi+widen)]*k+[(-10-widen,10+widen)]*(10-k)
                if o=='noise':cells[-2:]=[(-18-widen,-12+widen)]*2
                m=maxvar(cells,x-1,x+1)
                assert m>0
                # Lower bound using only the between-stratum contribution.
                floor=Q(10*k,9*(10-k))*max(0,lo-widen-x-1)**2
                u=math.sqrt(float(m))
                z=(x-1)*math.sqrt(10)/u
                box.append(dict(outcome=o,widen=widen,d=x,SD_floor=math.sqrt(float(floor)),variance_cap=m,SD_cap=u,min_t=z,p_cap=2*t.sf(z,9),
                    outer_low95=x-1-t.ppf(.975,9)*u/math.sqrt(10),outer_high95=x+1+t.ppf(.975,9)*u/math.sqrt(10)))
        for name,d,v in [('ordinary',3,36),('adjusted',3,35),('whole',4,35),('blocked',3,27),('varying',3,26),('contrast',3,24)]+[('epsilon'+str(j),j,9*j) for j in [1,1.5,2,2.5,3]]:
            p=f.sf(float(r['F']),d,v)
            models.append(dict(outcome=o,label=name,d=d,v=v,held_F=r['F'],p=p,at_05=p<.05,at_01=p<.01,at_001=p<.001))
    for n in [10,20,40]:
        for family in [1,3,6,21]:
            c=t.isf(.025/family,n-1)
            for target in [.8,.9]:
                def diff(z):return 1-ncf.cdf(c*c,1,n-1,z*z*n)-target
                dz=brentq(diff,0,9/math.sqrt(n))
                assert abs(diff(dz))<1e-9
                power.append(dict(n=n,family=family,power=target,minimum_dz=dz,points_for_sd10=10*dz,points_for_sd20=20*dz))
    for key,data in [('changes',means),('margin',paired),('power',power),('bounds',box),('reference',models)]:
        save(key+'.csv',data)
        print(key,len(data))
if __name__=='__main__':main()
