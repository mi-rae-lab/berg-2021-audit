"""Cross-check the second graphical reading and sensitivity to common score shifts."""
import decimal
import math
import sys
from scipy.stats import t
from pdf_figures import HERE, DOI, read_csv, emit
from decimal import Decimal as D

def sq(write):
    alt=read_csv(HERE/"data/sq_strokes.csv")
    bars=read_csv(HERE/"results/bars.csv")
    scatter=read_csv(HERE/"results/scatter.csv")
    assert len(alt)==12
    rows=[]
    for a in alt:
        b,=[b for b in bars if (b["panel"],b["channels"])==(a["fig3"],a["channels"])]
        assert a["outcome"]==b["outcome"] and D(a["printed_mean"])==D(b["printed_mean"])
        cap,line,lo,hi=[D(x) for x in [b["mean_est"],a["stroke_mean"],a["variant_min"],a["variant_max"]]]
        assert lo<=line<=hi and abs(cap-line)<D(".0161")
        printed=D(a["printed_mean"])
        outside=hi<printed-D(".05") or lo>printed+D(".05")
        assert (a["all_variants_outside_printed_bin"]=="True")==outside
        same=""
        if a["channels"]=="12":
            g,=[v for v in scatter if v["panel"]==a["fig4"]]
            assert g["outcome"]==b["outcome"] and a["paths"]=="10"
            assert abs(D(g["mean_est"])-D(a["scatter_mean"]))<D(".001")
            assert abs(D(g["r_est"])-D(a["scatter_r"]))<D(".00001")
            assert D(a["max_half_grid_residual"])<D(".005")
            same=D(a["half_grid_mean"]).quantize(D(".1"),rounding=decimal.ROUND_HALF_UP)==printed
            assert same
        rows.append([DOI,2758,a["fig3"],b["id"],b["outcome"],b["channels"],printed,
                     cap,line,abs(cap-line),outside,b["display_overlap_3px"],a["scatter_mean"],same])
    assert sum(r[10] for r in rows)==9
    assert sum(r[11]=="False" for r in rows)==3
    emit("sq_agreement","doi page panel id outcome channels printed_mean cap_mean stroke_mean abs_difference stroke_grid_misses cap_3px_overlaps scatter_mean half_grid_rounds_to_print",rows,write)

def shift(write):
    pairs=read_csv(HERE/"results/paired.csv")
    bars=read_csv(HERE/"results/bars.csv")
    rows=[]
    for p in pairs:
        b=next(b for b in bars if b["panel"]==p["panel"])
        k=100/(float(b["y0"])-float(b["y_max"]))
        g=float(p["gain"])
        se=float(p["SE"])
        # Shift every higher score by -3 pixels in score units and every lower
        # one by +3 (and conversely), so all changes move by the same amount.
        # SD is unchanged. No observations or adjusted fits are simulated.
        q=[min(1,12*t.sf(abs(g+sign*6*k)/se,9)) for sign in [-1,0,1]]
        assert abs(q[1]-float(p["bonferroni6_p"]))<2e-8
        rad=abs(abs(g)-t.isf(.05/12,9)*se)/(2*k)
        rows.append([DOI,2757,p["panel"],p["outcome"],p["low"],p["high"],
                     6*k,*q,rad,(min(q)<.05<=max(q))])
    assert [(r[2],r[4],r[5]) for r in rows if r[-1]]==[("2a","8","12"),("2b","10","12"),("2c","10","12")]
    emit("paired_shift","doi page panel outcome low high shift_pp bonf6_minus_shift bonf6_center bonf6_plus_shift uniform_radius_px crosses_0.05",rows,write)

if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Enable assertions. Optional argument --write")
    sq("--write" in sys.argv)
    shift("--write" in sys.argv)
