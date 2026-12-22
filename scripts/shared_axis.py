"""Exact primal and dual certificates for within-panel common calibration."""
from itertools import combinations
from fractions import Fraction as F
import sys
from pdf_figures import HERE, DOI, read_csv, emit

def determinant(matrix):
    (a,b,c),(d,e,f),(g,h,i)=matrix
    return a*(e*i-h*f)-b*(d*i-g*f)+c*(d*h-e*g)

def solve(A,b):
    d=determinant(A)
    if d==0:
        return None
    return tuple(F(determinant([list(row[:j])+[rhs]+list(row[j+1:]) for row,rhs in zip(A,b)]),d)
                 for j in range(3))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def constraints(rows):
    # Every row is (a, b, c, rhs, name), with a u + b v + c e >= rhs.
    system=[(1,0,1,0,"zero-min"),(-1,0,1,0,"zero-max"),
            (0,1,1,0,"top-min"),(0,-1,1,0,"top-max")]
    z,h=[F(rows[0][k]) for k in ("y0","y_max")]
    R=100 if rows[0]["panel"].startswith("2") else 10
    assert len(rows)==4
    for b in rows:
        assert F(b["y0"])==z and F(b["y_max"])==h
        mean=(F(b["y_top"])+F(b["y_bottom"]))/2
        target=F(b["printed_mean"])
        step=F(b["rounding_halfstep"])
        l,r=target-step,target+step
        lower=l*(z-h)-R*(z-mean)
        upper=R*(z-mean)-r*(z-h)
        system.extend([(R-l,l,R,lower,b["id"]+"-low"),
                       (r-R,-r,R,upper,b["id"]+"-high")])
    return system

def certificate(rows):
    system=constraints(rows)
    for subset in combinations(system,3):
        A=[line[:3] for line in subset]
        rhs=[line[3] for line in subset]
        x=solve(A,rhs)
        if x is None or not all(dot(x,row)>=row[3] for row in system):
            continue
        u,v,e=x
        if F(rows[0]["y0"])+u<=F(rows[0]["y_max"])+v:
            continue
        weights=solve(list(zip(*A)),(0,0,1))
        if min(weights)<0:
            continue
        # The weighted sum of inequalities lower-bounds e at the attained value.
        assert tuple(dot(weights,col) for col in zip(*A))==(0,0,1)
        assert dot(weights,rhs)==e
        return u,v,e," ".join(line[4] for line in subset)," ".join(map(str,weights))
    raise ValueError("No certificate")

def main(write):
    bars=read_csv(HERE/"results/bars.csv")
    radii=read_csv(HERE/"results/radii.csv")
    out=[]
    for key in ("2a","2b","2c","2d","3a","3b","3c"):
        data=[r for r in bars if r["panel"]==key]
        lower=max(F(a["radius_ratio"]) for a in radii if a["panel"]==key)
        u,v,e,active,weights=certificate(data)
        assert e>=lower and 0<=e<5
        out.append([DOI,data[0]["page"],key,data[0]["outcome"],lower,u,v,e,float(e),active,weights])
    assert [r[7] for r in out]==list(map(F,[".07","0","1.4125","0","135/28","2.21","4.3825"]))
    emit("shared_axis","doi page panel outcome maximum_cell_radius_px zero_tick_shift_px top_tick_shift_px radius_exact_px radius_px active_constraints dual_weights",out,write)

if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Enable assertions. Optional argument --write")
    main("--write" in sys.argv)
