"""Distance association check from aggregate graph moments only."""
from math import sqrt, acos, asin, cos, pi
import csv
import sys
from pdf_figures import HERE, emit, DOI
from paired import records

def check(source,write):
    text=list(csv.DictReader(source.read_text().splitlines()))
    moments=records("paired_moments")
    bars=records("bars")
    distances=records("distance_moments")
    assert len(moments)==len(distances)==4
    out=[]
    for m,r in zip(moments,distances):
        assert r["panel"]==m["panel"] and r["n"]==m["n"]=="10"
        n=10
        def value(name):
            return float(r[name] if name in r else m[name])
        b=next(d for d in bars if d["panel"]==r["panel"])
        k=100/(float(b["y0"])-float(b["y_max"]))
        u=value("sum_m")
        sd_m=sqrt((value("sum_m2")-u*u/n)/(n-1))
        for low in [None,8,10]:
            # In pixel units, gain is y_low minus y_high.
            sy=-value("sum_y12")
            syy=value("sum_sq_y12")
            smy=-value("dot_m_y12")
            if low:
                sy+=value(f"sum_y{low}")
                syy+=value(f"sum_sq_y{low}")-2*value(f"dot_{low}_12")
                smy+=value(f"dot_m_y{low}")
            sd_y=sqrt((syy-sy*sy/n)/(n-1))
            rho=(smy-u*sy/n)/((n-1)*sd_m*sd_y)
            semisc=1 if low is None else 2
            delta=asin(sqrt(n)*.005/(3*sd_m))+asin(sqrt(n)*semisc/(3*k*sd_y))
            left=cos(min(pi,acos(rho)+delta))
            right=cos(max(0,acos(rho)-delta))
            kind="pearson_gain" if low else "pearson12"
            source_row=next(d for d in text if d["kind"]==kind and d["outcome"]==m["outcome"])
            target=float(source_row["r"])
            status="exploratory proxy for comparison" if low==10 else "conditional graph estimate"
            out.append([DOI,2755,2757,r["panel"],m["outcome"],"12" if low is None else f"12-{low}",
                        source_row["id"],source_row["condition"],source_row["r"],rho,sd_m,k*sd_y,
                        left,right,left<=target+.005 and right>=target-.005,status])
            assert left<=rho<=right
    emit("distance","doi page_table page_graph panel outcome graph_condition source_id source_condition source_r estimated_r SD_distance_mm SD_outcome_pp sensitivity_low sensitivity_high intersects_source_r_bin status",out,write)

if __name__=="__main__":
    from pathlib import Path
    if not __debug__ or len(sys.argv) not in (2,3) or (len(sys.argv)==3 and sys.argv[2]!="--write"):
        raise SystemExit("Use python -B distance.py path/to/source_A.csv [--write] with assertions enabled")
    check(Path(sys.argv[1]),len(sys.argv)==3)
