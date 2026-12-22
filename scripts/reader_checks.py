"""Compare blinded-pass aggregates to the other readers, captions and reported bins."""
from fractions import Fraction as Q
from math import sqrt
from scipy.stats import t
from pdf_figures import HERE, DOI, read_csv, emit
import sys

def check(write=False):
    def source(name):
        return read_csv(HERE/"data/reader"/(name+".csv"))
    text=read_csv(HERE/"data/source_A.csv")
    paired=read_csv(HERE/"results/paired.csv")
    prior=read_csv(HERE/"results/distance.csv")
    counts=source("count_evidence")
    thresholds=source("thresholds")
    any_measure=source("any_measure")
    change=source("changes")
    coef=source("distance")
    assert len(change)==len(coef)==8 and len(counts)==4 and len(thresholds)==32
    assert len(any_measure)==2 and any_measure[0]["any_gain_ge10pp"]=="9"
    target,=[e for e in text if e["id"]=="A145"]
    assert target["raw"]=="17%–25%" and target["condition"]=="12 vs 8"
    assert [r["scenario"] for r in counts]==["nominal","half_pp","three_px","one_pp"]
    # Separate stress test on the original graphical read, clipping subpixel
    # overshoot to [0,100]. The individual coordinates remain undistributed.
    edges=read_csv(HERE/"data/edge_checks.csv")
    assert len(edges)==4 and sum(int(r["outside_axis"]) for r in edges)==4
    for edge in edges:
        z,=[v for v in paired if v["panel"]==edge["panel"] and v["low"]=="8" and v["high"]=="12"]
        assert edge["entries"]=="30" and float(edge["max_overrun_pp"])<.104
        assert abs(float(z["gain"])-float(edge["clipped_gain8"]))<.011
        assert abs(float(z["SD"])-float(edge["clipped_SD8"]))<.004
        assert edge["count_ge10pp"]=="5"
    lower=Q(edges[2]["min_possible_max_gain8_pp"])
    assert lower-600/Q(483)>Q(51,2) and lower-2<Q(51,2)
    assert (lower*483-600)/489<Q(51,2)
    print("Edge clipping and fixed versus variable calibration checks passed.")
    summary=[]
    for c,e in zip(counts,[Q(0),Q(1,2),Q(300,482),Q(1)]):
        assert (c["panel"],c["start"],c["end"],c["n"])==("AzBio +5 dB","8","12","10")
        sizes=[int(c[k]) for k in ("start_at_or_below","end_at_or_above")]
        assert sizes==[5,6] and sum(sizes)-10==int(c["forced_overlap_n"])==1
        assert Q(c["start_cutoff_pct"])==9 and Q(c["end_cutoff_pct"])==36
        forced=36-9-2*e
        assert abs(Q(c["per_score_error_pp"])-e)<Q(1,10**5)
        assert abs(Q(c["min_gain_in_overlap_pp"])-forced)<Q(1,10**5)
        assert (forced>Q(51,2))==(c["excludes_25pp_rounded_to_nearest"]=="True")
        assert (forced>25)==(c["excludes_reported_25pp"]=="True")
    for i,(r,g) in enumerate(zip(change,coef)):
        panel=["CNC","AzBio quiet","AzBio +5 dB","Vowels"][i%4]
        name=["cnc","quiet","noise","vowels"][i%4]
        baseline=["8","10"][i//4]
        assert r["panel"]==g["panel"]==panel and r["start"]==g["start"]==baseline
        assert r["end"]==g["end"]=="12" and r["n"]=="10"
        ref,=[x for x in paired if x["outcome"]==name and x["low"]==baseline and x["high"]=="12"]
        d,=[x for x in prior if x["outcome"]==name and x["graph_condition"]=="12-"+baseline]
        assert abs(float(r["change_mean_pp"])-float(ref["gain"]))<.2
        assert abs(float(r["change_sd_pp"])-float(ref["SD"]))<.2
        assert abs(float(r["end_mean_pct"])-float(r["start_mean_pct"])-float(r["change_mean_pp"]))<.0001
        assert Q(d["source_r"])==Q(g["published_r_8_to_12"])
        c=float(g["change_r"])
        assert abs(float(d["estimated_r"])-c)<.025
        assert abs(2*t.sf(abs(c)*sqrt(8/(1-c*c)),8)-float(g["change_p_unadjusted"]))<.00002
        assert abs(abs(c-float(d["source_r"]))-float(g["abs_gap_to_published_change"]))<.00002
        gaps=[]
        for e in ["05","1"]:
            L,U=[float(g[f"bound_{e}pp_{end}"]) for end in ["low","high"]]
            assert L<=c<=U
            target=float(d["source_r"])
            gaps.append(L<=target+.005 and U>=target-.005)
        assert gaps==([False,name=="noise"] if baseline=="8" else [True,True])
        tests=[z for z in thresholds if z["panel"]==panel and z["start"]==baseline]
        assert len(tests)==4
        for j,z in enumerate(tests):
            assert z["scenario"]==counts[j]["scenario"]
            e=float(z["per_score_error_pp"])
            assert 0<=int(z["gain_count_min"])<=int(r["gain_ge10pp"])<=int(z["gain_count_max"])<=10
            assert abs(float(z["ordered_max_gain_low_pp"])+2*e-float(r["min_possible_max_gain_pp"]))<.00002
            assert abs(float(z["fixed_max_gain_high_pp"])-2*e-float(r["max_gain_ge10pp"]))<.00002
        if baseline=="8":
            assert int(r["gain_ge10pp"])==5
            reported,=[x for x in text if x["column"]=="improved count" and x["outcome"]==name]
            assert int(reported["value"])==[5,5,4,6][i]
            assert float(g["min_abs_gap_with_one_swap"])>.005
            assert abs(float(g["relative_change_r"])-target)>.005
            if i<3:
                assert float(g["RAU_change_r_low"])>target+.005
            summary.append([DOI,2757,ref["panel"],name,reported["id"],reported["value"],
                            r["gain_ge10pp"],tests[-1]["gain_count_min"],tests[-1]["gain_count_max"],
                            r["change_mean_pp"],ref["gain"],target,g["change_r"],coef[i+4]["change_r"]])
    emit("reader_summary","doi page panel outcome count_id printed_count estimated_count min_count_1pp max_count_1pp gain_reader_pp gain_primary_pp printed_r8 estimated_r8 estimated_r10",summary,write)
    print("Independent reading checked against effect directions, counts, gains and eight change correlations.")
if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Enable assertions. Optional argument --write")
    check("--write" in sys.argv)
