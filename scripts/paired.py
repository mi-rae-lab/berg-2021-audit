"""Exploratory aggregate analysis. Input moments are readings of Fig. 2."""
from pdf_figures import HERE, DOI, emit
from itertools import combinations
import csv
import io
import sys
import itertools
from math import sqrt
import numpy as np
from scipy.stats import t
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

def records(name):
    with (HERE/("data" if name.endswith("_moments") else "results")/(name+".csv")).open() as stream:
        return list(csv.DictReader(stream))

def render(rows,write):
    plt.rcParams.update({"font.family":"DejaVu Sans","svg.hashsalt":"AuditedBergPanels",
                         "text.color":"#15344d","ytick.color":"#15344d","xtick.color":"#345368",
                         "font.size":11,"axes.spines.top":False,"axes.spines.left":False,
                         "axes.spines.right":False,"axes.edgecolor":"#c2ced7",
                         "xtick.major.size":0,"ytick.major.size":0})
    fig=plt.figure(figsize=(12,6))
    ax=fig.add_axes([.22,.25,.53,.49])
    fig.text(.045,.908,"What the paired traces suggest above eight channels",fontsize=20,weight="bold")
    fig.text(.045,.846,"Exploratory estimates from Berg et al. (2021), Fig. 2    /    Nominal 12 minus 8    /    Ten listeners",color="#475f72",fontsize=12)
    ax.set_yticks([3,2,1,0],["CNC words","Sentences in quiet","Sentences in noise","Vowels"])
    ax.set_ylim(-.5,3.5)
    ax.set_xlim(-6,30)
    ax.set_xticks([-5,0,5,10,15,20,25,30])
    ax.set_axisbelow(True)
    ax.grid(axis="x",color="#e3e9ee")
    ax.axvline(0,color="#5b7382",lw=1.4)
    ax.set_xlabel("Change in recognition (percentage points)",labelpad=11)
    ax.text(0,1.04,"Paired mean and nominal 95% t interval",weight="bold",transform=ax.transAxes)
    ax.text(1.055,1.04,"Gain     [lower, upper]",weight="bold",transform=ax.transAxes)
    for j,(d,lo,hi) in enumerate(rows):
        y=3-j
        ax.hlines(y,lo,hi,color="#137870",lw=2.7)
        ax.scatter([lo,hi],[y,y],marker="|",s=122,c="#137870",linewidths=2)
        ax.scatter([d],[y],s=104,c="#15344d",zorder=3,edgecolors="white")
        ax.text(1.06,(y+.5)/4,f"{d:4.1f}   [{lo:4.1f}, {hi:4.1f}]",va="center",
                family="DejaVu Sans Mono",transform=ax.transAxes)
    fig.text(.045,.078,"These raw-scale estimates assume correct symbol matching. Intervals omit reading error and multiple testing.",color="#475f72",fontsize=10.5)
    fig.text(.045,.036,"The article used different analyses and reported no significant recognition contrast above eight.",color="#475f72",fontsize=10.5)
    buf=io.BytesIO()
    fig.savefig(buf,format="svg",facecolor="white",metadata={"Date":None,"Creator":"Berg 2021 audit supplement"})
    plt.close(fig)
    dest=HERE/"figures/paired.svg"
    if write:
        dest.write_bytes(buf.getvalue())
    assert dest.read_bytes()==buf.getvalue()
    print("paired.svg matches")

def main(write):
    bars=records("bars")
    moments=records("paired_moments")
    assert len(moments)==4
    q=t.ppf(.975,9)
    q90=t.ppf(.95,9)
    out=[]
    graph=[]
    for row in moments:
        name=row["outcome"]
        n=int(row["n"])
        assert n==10 and row["doi"]==DOI
        selected=[b for b in bars if b["outcome"]==name and int(b["channels"])>=8]
        levels=[8,10,12]
        assert [int(b["channels"]) for b in selected]==levels
        z=float(selected[0]["y0"])
        span=z-float(selected[0]["y_max"])
        k=100/span
        sums=np.array([float(row[f"sum_y{i}"]) for i in levels])
        gram=np.diag([float(row[f"sum_sq_y{i}"]) for i in levels])
        for i,j in combinations(range(3),2):
            gram[i,j]=gram[j,i]=float(row[f"dot_{levels[i]}_{levels[j]}"])
        cov=(gram-np.outer(sums,sums)/n)*k*k/(n-1)
        mu=(z-sums/n)*k
        assert min(np.linalg.eigvalsh(cov))>0
        for i,b in enumerate(selected):
            assert abs(mu[i]-float(b["mean_est"]))<.16
            assert abs(sqrt(cov[i,i]/n)-float(b["SEM_est"]))<.16
        for i,j in combinations(range(3),2):
            d=mu[j]-mu[i]
            sd=sqrt(cov[i,i]+cov[j,j]-2*cov[i,j])
            rho=cov[i,j]/sqrt(cov[i,i]*cov[j,j])
            se=sd/sqrt(n)
            p=2*t.sf(abs(d)/se,9)
            lo,hi=d-q*se,d+q*se
            # Allow each matched symbol's vertical center to move three pixels.
            # Common tick-scale error cancels from t. These conservative bounds
            # do not include a symbol swap or a misread series.
            change=6*k
            sd_change=change*sqrt(n/(n-1))
            tmin=max(0,abs(d)-change)*sqrt(n)/(sd+sd_change)
            tmax=(abs(d)+change)*sqrt(n)/(sd-sd_change)
            pmin,pmax=2*t.sf(tmax,9),2*t.sf(tmin,9)
            assert pmin<=p<=pmax
            out.append([DOI,2757,row["panel"],name,levels[i],levels[j],n,
                        mu[i],mu[j],cov[i,j],rho,d,sd,se,lo,hi,p,min(1,6*p),
                        pmin,pmax,abs(d)+q90*se,"percentage points","exploratory graph estimate"])
            if (i,j)==(0,2):
                graph.append((d,lo,hi))
                print(name,"gain, SD, r, 95% limits, p, p range for 3 px",
                      *(round(x,5) for x in (d,sd,rho,lo,hi,p,pmin,pmax)))
    # Bound within-outcome six-pair Holm-Sidak across any three
    # uncomputed four-channel probabilities, by coordinate monotonicity.
    def stepdown(p,other):
        v=list(p)+[other]*3
        adjusted=[0.]*len(v)
        last=0.
        for idx,which in enumerate(sorted(range(6),key=v.__getitem__)):
            last=max(last,1-(1-v[which])**(6-idx))
            adjusted[which]=last
        return adjusted[:3]
    for name,group in itertools.groupby(out,key=lambda r:r[3]):
        block=list(group)
        prob=[r[16] for r in block]
        for row,L,U in zip(block,stepdown(prob,0.),stepdown(prob,1.)):
            assert row[16]-1e-12<=L<=U+1e-12 and U<=row[17]+1e-12
            row.extend([L,U])
    emit("paired","doi page panel outcome low high n low_mean high_mean covariance rho gain SD SE low95 high95 nominal_p bonferroni6_p p_low_3px p_high_3px symmetric_margin_boundary90 unit status hs_lower hs_upper",out,write)
    render(graph,write)

if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("Use python -B paired.py [--write] with assertions enabled")
    main("--write" in sys.argv)
