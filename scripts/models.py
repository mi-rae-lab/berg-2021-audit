"""Group C. Check two abstract moment constructions with Arb. No individual data."""
import csv
import io
import sys
from itertools import combinations
from pathlib import Path
from flint import arb as B, arb_mat, ctx

if not __debug__:
    raise RuntimeError("Assertions are required.")
ctx.prec = 256
RESULTS = Path(__file__).resolve().parents[1] / "results"
NAMES = ["CNC", "CNC SQ", "AzBio quiet", "AzBio quiet SQ", "AzBio noise",
         "AzBio noise SQ", "Vowels"]
PAIRS = list(combinations(range(4), 2))
LEVELS = [4, 8, 10, 12]
# Table II and section III.A-D of Berg et al. doi 10.1121/10.0004244.
# Numeric post hoc claims interpreted as adjusted p. NS uses the published decision.
MF = "14.23 9.21 12.41 14.58 9.64 8.12 4.07".split()
CF = "1.60 1.29 3.40 2.94 19.26 13.30 10.06".split()
ME = ".62 .51 .59 .63 .52 .48 .32".split()
CE = ".04 .04 .09 .08 .36 .28 .22".split()
MP = ["<.001"]*6 + [".008"]
CP = ".214 .263 .074 .095 <.001 .001 .003".split()
POST = [line.split() for line in (
    "<.001 <.001 <.001 NS NS NS",
    ".027 <.001 <.001 NS NS NS",
    "<.001 <.001 <.001 NS NS NS",
    ".001 <.001 <.001 NS .014 NS",
    ".030 .018 <.001 NS NS NS",
    ".020 .006 <.001 NS NS NS",
    "NS NS .040 NS NS NS")]
# Hypothetical interior values. M denotes the 4-df corrected model.
M = list(map(B, "14.23 9.21 12.41 14.584 9.64 8.12 4.07".split()))
C = list(map(B, "1.60 1.293 3.40 2.94 19.264 13.30 10.06".split()))
# Fixed feasibility certificates. Each entry supplies residual equicorrelation,
# normalized distance contrasts and normalized 8,10 positions between 4,12
# for the six transformed outcomes. Vowels use reported mean shape.
CERT = {
    "I": (".406", "-.00572326 .06051798 .26889678",
          """.67985476 .78699269 .55870814 .99070313 .72549020 .84313725
             .59807603 .87475246 .66985847 .68910530 .74491756 .83509154"""),
    "II": (".389", ".17769788 -.05156758 .26889678",
           """.66295382 .78541810 .53733779 .99550533 .72549020 .84313725
              .57171256 .87775226 .55355276 .78798877 .65393309 .93554223""")
}

def sf(x, d1, d2=35):
    """F survival, including the square of a two-sided Student t."""
    y = B(d2)/(d2+d1*x)
    p = y.beta_lower(B(d2)/2, B(d1)/2, regularized=True)
    assert p.rad() < B("1e-30") and p > 0 and p < 1
    return p

def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))

def center(a):
    return [x-sum(a)/len(a) for x in a]

def check(value, printed):
    if printed == "NS":
        assert value > B(".05")
    elif printed.startswith("<"):
        assert value < B(printed[1:])
    else:
        places = len(printed.partition(".")[2])
        assert abs(value-B(printed)) < B(1)/(2*10**places), (value, printed)
    assert value.rad() < B("1e-30")

def display(x):
    return x.str(28) if isinstance(x, B) else str(x)

def multivariate(lam):
    t = (B(437)/53).sqrt()
    d2 = B("32.5")*t-B("9.5")
    f = (lam**(-1/t)-1)*d2/21
    p = sf(f,21,d2)
    eta = 1-lam**(B(1)/3)
    for value, mark in zip((lam,d2,f,p,eta),(".22","84","2.78",".001",".40")):
        check(value,mark)
    return [lam,d2,f,p,eta,21*f/(21*f+d2)]

def pairwise(y,b,marks):
    stats = [(y[j]-y[i])/(2+(b[j]-b[i])**2).sqrt() for i,j in PAIRS]
    probs = [sf(x*x,1) for x in stats]
    order = sorted(range(6),key=lambda j:float(probs[j]))
    assert all(probs[i]<probs[j] for i,j in zip(order,order[1:]))
    rows = []
    adj = B(0)
    for rank,k in enumerate(order):
        adj = adj.max(1-(1-probs[k])**(6-rank))
        check(adj,marks[k])
        i,j = PAIRS[k]
        if marks[k] != "NS":
            assert stats[k] > 0
        rows.append([LEVELS[i],LEVELS[j],stats[k],probs[k],rank+1,adj,marks[k]])
    return rows

KEYS = "cnc cnc_sq quiet quiet_sq noise noise_sq vowels".split()
R12 = list(map(B,"-.430719 -.138392 -.403934 -.264054 -.704231 -.612069 -.7148".split()))
GAIN = list(map(B,"-.449918 .207572 .18505 .222324 .112024 .123944 -.183925".split()))

def source_check():
    """Compare independent entries with the blinded extraction."""
    path = RESULTS.parent/"data"/"source_A.csv"
    with path.open(encoding="utf-8-sig",newline="") as stream:
        source = list(csv.DictReader(stream))
    def row(kind,key,condition=None):
        item, = [x for x in source if x["kind"]==kind and x["outcome"]==key
                 and (condition is None or x["condition"]==condition)]
        return item
    def normalize(value):
        return value.replace("0.",".")
    w = row("wilks","joint")
    assert [w[k] for k in ["df1","df2","F","p","lambda","eta_p2"]] == [
        "21","84","2.78","0.001","0.22","0.40"]
    corrs = []
    for i,key in enumerate(KEYS):
        for kind,rank,ff,pp,ee in [("channel",3,MF,MP,ME),("distance",1,CF,CP,CE)]:
            d = row(kind,key)
            assert [d["df1"],d["df2"],d["F"],normalize(d["p"]),normalize(d["eta_p2"])] == [
                str(rank),"35",ff[i],pp[i],ee[i]]
        for k,(a,b) in enumerate(PAIRS):
            d = row("posthoc",key,f"{LEVELS[b]} vs {LEVELS[a]}")
            assert (normalize(d["p"]) if d["p"] else "NS")==POST[i][k]
            if not d["p"]:
                assert "nonsignificant" in d["status"]
        for kind,r in [("pearson12",R12[i]),("pearson_gain",GAIN[i])]:
            d = row(kind,key)
            p = sf(8*r*r/(1-r*r),1,8)
            check(r,d["r"])
            check(p,d["p"])
            corrs.append(["I and II",NAMES[i],kind,r,p,d["r"],d["p"]])
    assert [row("mean","vowels",str(c))["value"] for c in LEVELS]==["23","37","43","47"]
    return corrs

def extend(E):
    """Certify remaining Gram budget after choosing correlations at 12 and 12 minus 8."""
    def vector(r,index):
        return [2*r]+[2*(1-r*r).sqrt() if k==index else B(0) for k in range(7)]
    u12,u8 = [],[]
    for j in range(7):
        r = vector(R12[j],j)
        g = vector(GAIN[j],(j+1)%7)
        r[0] += C[j].sqrt()/2
        u12.append(r)
        u8.append([a-b for a,b in zip(r,g)])
    D = [(x[0]+y[0])/2 for x,y in zip(u12,u8)]
    K = arb_mat([[E[i,j]-dot(u12[i],u12[j])-dot(u8[i],u8[j])-2*D[i]*D[j]
                  for j in range(7)] for i in range(7)])
    minors = [arb_mat([[K[i,j] for i in range(n)] for j in range(n)]).det()
              for n in range(1,8)]
    assert all(v>0 for v in minors)
    return minors

def center_extension(E):
    """An alternative residual completion imposing zero listener sums on centered outcomes."""
    def vector(r,index):
        return [B('1.5')*r]+[B('1.5')*(1-r*r).sqrt() if k==index else B(0) for k in range(7)]
    u12,u8,s,d = [],[],[],[]
    a = B(".25")
    for j in range(7):
        r = vector(R12[j],j)
        g = vector(GAIN[j],(j+1)%7)
        v = [second-2*first for first,second in zip(r,g)]
        v[0] += a*C[j].sqrt()
        s.append(v)
        r[0] += C[j].sqrt()/2
        u12.append(r)
        u8.append([first-second for first,second in zip(r,g)])
        d.append(-(u12[j][0]+u8[j][0]+a*v[0])/(1-a*a).sqrt())
    K = arb_mat([[E[i,j]-dot(u12[i],u12[j])-dot(u8[i],u8[j])-
                  (dot(s[i],s[j])+d[i]*d[j])/2 for j in range(7)] for i in range(7)])
    minors = [arb_mat([[K[i,j] for i in range(n)] for j in range(n)]).det()
              for n in range(1,8)]
    assert all(v>0 for v in minors)
    return minors

def rms_vowels():
    # Coordinates 1,3,4 have fixed derivative signs (-,+,+) for centered SS.
    # With these set to minimizing endpoints, coordinate 2 minimizes at 37.5.
    # At maximizing endpoints the quadratic vertex is above 37.5, so choose 36.5.
    def rms(means,m,c):
        z = center(list(map(B,means.split())))
        return ((35+c)*dot(z,z)/(36*(4*m-c))).sqrt()
    entries = [["low","23.5 37.5 42.5 46.5","4.075","10.055"],
            ["center","23 37 43 47","4.07","10.06"],
            ["high","22.5 36.5 43.5 47.5","4.065","10.065"]]
    return [[k,x,m,c,rms(x,B(m),B(c))] for k,x,m,c in entries]

def construct(tag, rho, contrasts, shapes):
    rho = B(rho)
    assert 0 < rho < 1
    b = center([B(0),*map(B,contrasts.split())])
    w = list(map(B,shapes.split()))
    den = 1+dot(b,b)
    x,y = [],[]
    for i in range(7):
        v = center([B(0),*w[2*i:2*i+2],B(1)] if i<6 else list(map(B,[23,37,43,47])))
        x.append([e*((4*M[i]-C[i])/dot(v,v)).sqrt() for e in v])
        y.append([e+C[i].sqrt()*a for e,a in zip(x[i],b)])
    H = arb_mat([[dot(u,v)-dot(u,b)*dot(v,b)/den for v in y] for u in y])
    E = arb_mat([[B(35)*(1 if i==j else rho) for j in range(7)] for i in range(7)])
    assert E.det()>0 and (H+E).det()>0
    assert arb_mat([[H[i,j] for i in range(3)] for j in range(3)]).det()>0
    wilks = E.det()/(H+E).det()
    mv = [tag,rho,(den-1)/den,*multivariate(wilks)]
    uni = []
    pairs = []
    for i,name in enumerate(NAMES):
        m = (dot(x[i],x[i])+C[i])/4
        c = C[i]
        values = [m,sf(m,4),4*m/(4*m+35),c,sf(c,1),c/(c+35)]
        marks = [MF[i],MP[i],ME[i],CF[i],CP[i],CE[i]]
        for value,mark in zip(values,marks,strict=True):
            check(value,mark)
        f = H[i,i]/3
        assert abs(3*f-(4*m-(dot(x[i],b)-c.sqrt())**2/den)) < B("1e-30")
        prob = sf(f,3)
        if i == 6:
            assert (prob < B(".05") if tag=="I" else prob > B(".05"))
        uni.append([tag,name,*values,f,prob,3*f/(3*f+35)])
        pairs.extend([[tag,name,*row] for row in pairwise(y[i],b,POST[i])])
    return mv,uni,pairs,extend(E),center_extension(E)

def tables():
    mrows = [["hypothetical","residual_rho","distance_on_groups_R2","Lambda",
              "Rao_df2","F_21_df2","p","eta_determinant","eta_from_F"]]
    urows = [["hypothetical","outcome","F_model4","p_model4","eta_model4","F_cov1",
              "p_cov1","eta_cov1","F_channels3","p_channels3","eta_channels3"]]
    prows = [["hypothetical","outcome","from","to","t35","p_raw","rank","p_stepdown","paper"]]
    gram = [["hypothetical","extension",*[f"K_minor{j}" for j in range(1,8)]]]
    for tag,args in CERT.items():
        mv,uni,pairs,minors,centered = construct(tag,*args)
        gram.extend([[tag,"additive x",*minors],[tag,"listener-centered outcomes",*centered]])
        mrows.append(mv)
        urows.extend(uni)
        prows.extend(pairs)
    orows = [["assumption","outcome","F_channels3","p_channels3","eta_channels3"]]
    for name,m,c in zip(NAMES,map(B,MF),map(B,CF)):
        q = 4*m-c
        orows.append(["orthogonal at printed centers",name,q/3,sf(q/3,3),q/(q+35)])
    # Vowels, most favorable rounding endpoints under orthogonality.
    bound = 4*B("4.075")-B("10.055")
    assert 1-(1-sf(bound,1))**6 > B(".099")
    return {"models_wilks":mrows,"models_omnibus":urows,"models_pairs":prows,
            "models_orthogonal":orows, "models_residual":gram,
            "models_correlations":[["hypothetical","outcome","comparison","r","p","paper_r","paper_p"],
                                   *source_check()],
            "models_sem":[["hypothetical","means","M","C","RMS_SEM_pp"],*rms_vowels()]}

if __name__ == "__main__":
    if sys.argv[1:] not in ([],["--write"]):
        raise SystemExit("usage: python scripts/models.py [--write]")
    for key,rows in tables().items():
        out = io.StringIO()
        csv.writer(out,lineterminator="\n").writerows([list(map(display,row)) for row in rows])
        path = RESULTS/(key+".csv")
        data = out.getvalue().encode()
        if "--write" in sys.argv:
            path.write_bytes(data)
        assert data == path.read_bytes(), key
        print(key,len(rows)-1,"rows verified")
    print("Two abstract GLMs match the selected bins after relabeling. Opposite vowel channel decisions.")
