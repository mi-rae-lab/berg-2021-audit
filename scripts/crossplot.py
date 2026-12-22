"""Compare checks from printed and graphical evidence without person-level data."""
import io
import sys
from decimal import Decimal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pdf_figures import HERE, read_csv

def main(write=False):
    plt.rcParams.update({"font.family":"DejaVu Sans","svg.hashsalt":"BergRecheck",
       "text.color":"#143652","ytick.color":"#143652","xtick.color":"#415e73",
       "font.size":11,"axes.spines.top":False,"axes.spines.left":False,
       "axes.spines.right":False,"axes.edgecolor":"#c2ced7",
       "xtick.major.size":0,"ytick.major.size":0})
    navy,blue,teal,orange,gray="#143652","#2a6193","#007a76","#b74321","#486275"
    fig=plt.figure(figsize=(12,6.35))
    fig.text(.045,.913,"Which readings agree with the printed results?",fontsize=20,weight="bold")
    fig.text(.046,.851,"Berg et al. (2021)    /    Reported values and independent graph estimates    /    Ten listeners",color=gray,fontsize=12)
    a=fig.add_axes([.13,.32,.335,.36])
    b=fig.add_axes([.64,.32,.274,.36])
    fig.text(.046,.748,"Distance and recognition gain",weight="bold",fontsize=14)
    fig.text(.531,.748,"Sound quality in noise at 12",weight="bold",fontsize=14)
    for ax in (a,b):
        ax.set_axisbelow(True)
        ax.grid(axis="x",color="#dde7ec",linewidth=1)
        ax.set_ylim(-.6,3.6)
        ax.tick_params(axis="y",pad=9)
        ax.tick_params(axis="x",pad=7)
    a.axvline(0,color="#88a1b1",lw=1.2)
    a.set_xlim(-.59,.59)
    a.set_xticks([-.5,-.25,0,.25,.5],["−.50","−.25","0",".25",".50"])
    a.set_yticks([3,2,1,0],["CNC","Quiet","Noise","Vowels"])
    dist=read_csv(HERE/"results/distance.csv")
    for j,task in enumerate(["cnc","quiet","noise","vowels"]):
        x,y=[e for e in dist if e["outcome"]==task and e["graph_condition"]!="12"]
        assert x["graph_condition"]=="12-8" and y["graph_condition"]=="12-10"
        assert x["source_r"]==y["source_r"]
        reported=float(x["source_r"])
        vs8,vs10=float(x["estimated_r"]),float(y["estimated_r"])
        assert abs(reported-vs10)<abs(reported-vs8)
        a.hlines(3-j,min(reported,vs8,vs10),max(reported,vs8,vs10),lw=1.6,color="#b9cbd3")
        for val,shift,m,c,label in [(reported,.135,"s",navy,"Printed 12−8"),(vs8,0,"o",orange,"Read 12−8"),(vs10,-.135,"D",teal,"Read 12−10")]:
            a.scatter(val,3-j+shift,marker=m,color=c,edgecolor="white",linewidth=.85,s=74,
                      zorder=3,label=label if j==0 else None)
    a.set_xlabel("Pearson r with mean electrode distance",labelpad=9)
    a.legend(ncol=3,loc="upper center",bbox_to_anchor=(.41,-.282),frameon=False,
             handletextpad=.1,columnspacing=.8,fontsize=10)
    bars=read_csv(HERE/"results/bars.csv")
    strokes=read_csv(HERE/"data/sq_strokes.csv")
    p,=[r for r in strokes if r["fig4"]=="4f"]
    q,=[r for r in bars if r["id"]=="A077"]
    s,=[r for r in read_csv(HERE/"results/scatter.csv") if r["panel"]=="4f"]
    assert Decimal(p["printed_mean"])==Decimal(q["printed_mean"])==Decimal(s["printed_mean"])
    vals=[float(q["printed_mean"]),float(q["mean_est"]),float(p["stroke_mean"]),float(s["mean_est"])]
    b.set_xlim(2.955,3.47)
    b.set_xticks([3.0,3.1,3.2,3.3,3.4])
    b.set_yticks([3,2,1,0],["Text","Bar 3c","Line 3c","Dots 4f"])
    b.axvspan(vals[0]-.05,vals[0]+.05,color="#e5edf3",alpha=.9)
    b.axvline(vals[0]-.05,color=navy,ls=(0,(3,3)),lw=1)
    err=float(q["mean_tol_3px"])
    spans=[(vals[0]-.05,vals[0]+.05),(vals[1]-err,vals[1]+err),
           (float(p["variant_min"]),float(p["variant_max"])),
           (vals[3]-float(s["mean_tol_0.05pt"]),vals[3]+float(s["mean_tol_0.05pt"]))]
    for j,(v,(L,H),color) in enumerate(zip(vals,spans,[navy,orange,orange,teal])):
        b.hlines(3-j,L,H,color=color,lw=2.4)
        b.scatter([L,H],[3-j,3-j],marker="|",s=75,c=color,linewidths=1.5)
        b.scatter(v,3-j,marker="s" if j==0 else "o",s=62,c=color,edgecolors="white",linewidth=1,zorder=4)
        b.text(1.05,(3.6-j)/4.2,f"{v:.3f}" if j else f"{v:.1f}",color=color,transform=b.transAxes,
               va="center",fontsize=11,weight="bold")
    b.set_xlabel("Mean rating",labelpad=9)
    fig.text(.531,.158,"Shading marks the rounding interval for 3.4.",color=gray,fontsize=10.5)
    fig.text(.045,.083,"Left   Raw percentages and Table I distances. The original change calculation is unknown.",color=gray,fontsize=10.5)
    fig.text(.045,.042,"Right   Bars show display or reading allowances, not sampling intervals. Dots and line estimates use different figures.",color=gray,fontsize=10.5)
    buf=io.BytesIO()
    fig.savefig(buf,format="svg",facecolor="white",metadata={"Date":None,"Creator":"Berg 2021 audit"})
    dest=HERE/"figures/crosschecks.svg"
    if write:
        dest.write_bytes(buf.getvalue())
    assert dest.read_bytes()==buf.getvalue()
    plt.close(fig)
    print("crosschecks.svg matches")

if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Enable assertions. Optional argument --write")
    main("--write" in sys.argv)
