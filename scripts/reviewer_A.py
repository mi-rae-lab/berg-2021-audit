"""Second arithmetic route for the PMC extraction. Run with Python 3, standard library only."""
import csv
import math
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Assertions required")
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def survival(f, d, v):
    """F right tail via finite incomplete-beta recurrences at integer degrees."""
    x = v / (v + d * f)
    a = .5 if v % 2 else 1.
    b = .5 if d % 2 else 1.
    if a == b == .5:
        value, beta = 2 * math.asin(math.sqrt(x)) / math.pi, math.pi
    elif a == 1:
        value, beta = 1 - (1 - x)**b, 1 / b
    else:
        value, beta = x**a, 1 / a
    while a < v / 2:
        value -= x**a * (1 - x)**b / (a * beta)
        beta *= a / (a + b)
        a += 1
    while b < d / 2:
        value += x**a * (1 - x)**b / (b * beta)
        beta *= b / (a + b)
        b += 1
    return value


def pearson10(r):
    """Two-sided null tail, n=10. Use nonnegative r."""
    return 1 - (35*r - 35*r**3 + 21*r**5 - 5*r**7)/16


def pbin(p):
    return (Q(0), Q(p[1:])) if p.startswith('<') else (Q(p)-Q(1,2000), Q(p)+Q(1,2000))


def univariate(row,d):
    f,e = Q(row['F']),Q(row['eta_p2'])
    v = int(row['df2'])
    h = Q(1,200)
    if d == 3:
        # Strict gap even when both tie points are allowed.
        assert d*(f+h)/(d*(f+h)+v) < e-h
    lo = max(f-h, v*(e-h)/(d*(1-e+h)))
    hi = min(f+h, v*(e+h)/(d*(1-e-h)))
    a,b = pbin(row['p'])
    ok = lo < hi and max(survival(float(hi),d,v),a) < min(survival(float(lo),d,v),b)
    return float(d*f/(v+d*f)),survival(float(f),d,v),ok


def main():
    with (BASE / 'data/source_A.csv').open(encoding='utf8',newline='') as fp:
        rows = list(csv.DictReader(fp))
    h=Q(1,200)
    assert len(rows)==len({r['id'] for r in rows})
    assert [sum(r['kind']==k for r in rows) for k in
            ('wilks','channel','distance','posthoc','mean','pearson12','pearson_gain')]==[1,7,7,42,28,7,7]
    assert sum(r['kind']=='posthoc' and bool(r['p']) for r in rows)==20
    for r in rows:
        kind = r['kind']
        if kind in ('channel','distance'):
            for d in ([3,4] if kind=='channel' else [1]):
                eta,p,ok = univariate(r,d)
                print(r['id'],r['outcome'],d,'central eta %.7f p %.9g compatible'%(eta,p),ok)
                assert ok == (d!=3)
        elif kind.startswith('pearson'):
            x = abs(Q(r['r']))
            a,b = pbin(r['p'])
            pmin,pmax = pearson10(x+h),pearson10(x-h)
            ok = max(a,pmin)<min(b,pmax)
            print(r['id'],kind,r['outcome'],'p in (%.8f, %.8f) compatible'%(float(pmin),float(pmax)),ok)
            assert ok
        elif kind=='wilks':
            d,v,f = int(r['df1']),int(r['df2']),float(r['F'])
            print(r['id'],'central multivariate p %.10f'%survival(f,d,v))
    print('Source A checks passed.')


if __name__=='__main__':
    main()

