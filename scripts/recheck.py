"""Independent checks on published aggregates and the geometry of the figures."""
from fractions import Fraction as Q
from itertools import product
from math import acos, asin, sin, sqrt
from scipy.stats import t
import sys
from pdf_figures import HERE, read_csv, DOI, emit

def required(z,h,a,b,R,target):
    # Uniform coordinate perturbation radius, including both endpoint ticks.
    return abs(target*(z-h)-R*(z-(a+b)/2))/(2*R)

def bar_checks(write):
    inputs=read_csv(HERE/"data/bar_coordinates.csv")
    bars=read_csv(HERE/"results/bars.csv")
    text=read_csv(HERE/"data/source_A.csv")
    assert len(inputs)==len(bars)==28
    rows=[]
    vowels=[]
    for r,b in zip(inputs,bars):
        assert (r["panel"],r["channels"])==(b["panel"],b["channels"])
        datum,=[v for v in text if v["id"]==b["id"]]
        assert datum["kind"]=="mean" and datum["value"]==b["printed_mean"]
        z,h,a,c=[Q(r[key]) for key in ("y0","y_max","y_top","y_bottom")]
        R=100 if r["panel"][0]=="2" else 10
        y=R*(z-(a+c)/2)/(z-h)
        se=R*(c-a)/(2*(z-h))
        assert abs(y-Q(b["mean_est"]))<=Q(1,10**8)
        assert abs(se-Q(b["SEM_est"]))<=Q(1,10**8)
        center=Q(datum["value"])
        delta=Q(1,2) if R==100 else Q(1,20)
        target=min(max(y,center-delta),center+delta)
        radius=required(z,h,a,c,R,target)
        # Separate enumeration of endpoint extrema. No paired score input.
        for e in (1,2,3,4,5):
            means=[R*(z+dz-(a+da+c+dc)/2)/(z+dz-h-dh)
                   for dz,dh,da,dc in product((-e,e),repeat=4)]
            assert min(means)==y-2*e*R/(z-h) and max(means)==y+2*e*R/(z-h)
            assert (radius<=e)==(min(means)<=center+delta and max(means)>=center-delta)
        assert (radius<=3)==(b["display_overlap_3px"]=="True")
        if r["panel"]=="2d":
            vowels.append((y,se))
        rows.append([DOI,b["page"],b["panel"],b["id"],b["outcome"],b["channels"],y,se,
                     b["printed_mean"],target,radius,float(radius),radius<=3,radius<=4,radius<=5])
    assert [r[3] for r in rows if not r[-3]]==["A018","A020","A077"]
    assert [r[3] for r in rows if not r[-2]]==["A077"]
    assert all(r[-1] for r in rows)
    assert rows[-1][10]==Q(1753,400)
    emit("radii","doi page panel source_id outcome channels mean_ratio SEM_ratio printed_mean nearest_bin_point radius_ratio radius_px admits_3px admits_4px admits_5px",rows,write)
    # Exact decomposition for balanced raw-scale vowel observations.
    m,c=[Q(next(r["F"] for r in text if r["outcome"]=="vowels" and r["kind"]==test))
         for test in ("channel","distance")]
    center=sum(a for a,b in vowels)/4
    need2=(35+c)*sum((a-center)**2 for a,b in vowels)/(36*(4*m-c))
    read2=sum(b*b for a,b in vowels)/4
    shift=abs(sqrt(need2/read2)-1)*max(b for a,b in vowels)*482/100
    assert 0<shift<.104
    print("Vowel RMS marginal SEM, observed / required, largest uniform cap shift in px",
          *(round(x,6) for x in (sqrt(read2),sqrt(need2),shift)))

def scatter_checks(write):
    # Change the direction of the centered vertical vector in its plane with
    # the horizontal vector. Preserve its mean and norm. This is a witness
    # about a single correlation only. No point coordinates are reconstructed.
    moments=read_csv(HERE/"data/scatter_moments.csv")
    graph=read_csv(HERE/"results/scatter.csv")
    rows=[]
    for r,g in zip(moments,graph,strict=True):
        assert g["panel"]==r["panel"]
        signed=-float(r["r_down"])
        p0=float(g["p_label"])
        target_t=t.isf(p0/2,8)
        target_r=-target_t/sqrt(8+target_t**2)
        p=2*t.sf(abs(signed)*sqrt(8/(1-signed*signed)),8)
        assert abs(p-float(g["p_est"]))<1e-8
        already=abs(p-p0)<.0005
        goal=signed if already else target_r
        assert abs(goal-float(g["r_label"]))<.005
        norm=3*float(r["sd_y"])
        step=2*norm*sin(abs(acos(signed)-acos(goal))/2)
        # Two independent ways of computing the norm displacement.
        direct=norm*sqrt((signed-goal)**2+(sqrt(1-signed*signed)-sqrt(1-goal*goal))**2)
        assert abs(step-direct)<1e-12
        assert step<.05 and abs(2*t.sf(abs(goal)*sqrt(8/(1-goal*goal)),8)-p0)<.0005
        rows.append([DOI,2759,r["panel"],g["id"],g["r_label"],g["p_label"],signed,p,already,
                     goal,step,step<.05])
    assert [r[2] for r in rows if not r[8]]==["4b","4d"]
    emit("scatter_witness","doi page panel source_id printed_r printed_p center_r center_p center_p_in_bin admissible_r vertical_L2_shift_pt fits_within_0.05pt",rows,write)

def compare_readers(write):
    primary=read_csv(HERE/"results/paired.csv")
    second=read_csv(HERE/"data/alt-paired.csv")
    distance=read_csv(HERE/"results/distance.csv")
    assert len(primary)==len(second)==len(distance)==12
    rows=[]
    for a,b in zip(primary,second):
        assert (a["panel"],a["low"],a["high"])==(b["panel"],b["from"],b["to"])
        assert a["doi"]==b["doi"]==DOI
        fields=[("gain","gain_pp"),("SD","sd_gain_pp"),("rho","r_pair")]
        errors=[abs(float(a[k])-float(b[l])) for k,l in fields]
        assert errors[0]<.3 and errors[1]<.2 and errors[2]<.01
        assert abs(float(b["sd_gain_pp"])**2-float(b["var_from_pp2"])-float(b["var_to_pp2"])+2*float(b["cov_pp2"]))<.025
        if a["high"]=="12":
            d,=[d for d in distance if d["panel"]==a["panel"] and d["graph_condition"]=="12-"+a["low"]]
            assert abs(float(d["estimated_r"])-float(b["r_distance_gain"]))<.02
        rows.append([DOI,2757,a["panel"],a["outcome"],a["low"],a["high"],*errors])
    emit("reader_comparison","doi page panel outcome low high abs_gain_pp abs_SD_pp abs_pair_r",rows,write)
    for panel in ["2a","2b","2c","2d"]:
        pairs=[x for x in distance if x["panel"]==panel and x["graph_condition"]!="12"]
        assert [r["graph_condition"] for r in pairs]==["12-8","12-10"]
        assert len(set(r["source_id"] for r in pairs))==1
        target=float(pairs[0]["source_r"])
        for rr in ([float(a["estimated_r"]) for a in pairs],
                   [float(a["r_distance_gain"]) for a in second if a["panel"]==panel and a["to"]=="12"]):
            assert len(rr)==2 and abs(rr[1]-target)<abs(rr[0]-target)
    print("All four raw gain-correlation comparisons agree in direction of the discrepancy across two extractions.")

if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Use python -B scripts/recheck.py [--write] with assertions enabled")
    for check in (bar_checks,scatter_checks,compare_readers):
        check("--write" in sys.argv)
