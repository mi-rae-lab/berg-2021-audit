"""Recheck only aggregate quantities. No individual points are written."""
import csv
import io
import re
import sys
import argparse
from pathlib import Path
from statistics import correlation, stdev
from math import sqrt
from itertools import combinations
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
from diagnostic import midpoint
from PIL import Image
from statistics import mean
F=[
(2,"cnc",(105,497,15),[165,310,456,601],[(321,366),(183,230),(167,205),(125,155)],147),
(2,"quiet",(800,498,15),[860,1004,1149,1293],[(286,365),(114,176),(97,137),(66,93)],90),
(2,"noise",(108,1030,547),[169,315,461,608],[(976,1015),(861,939),(864,935),(816,887)],868),
(2,"vowels",(808,1030,547),[869,1015,1161,1308],[(878,955),(807,891),(791,858),(766,842)],787),
(3,"cnc_sq",(130,452,38),[187,326,465,604],[(330,368),(212,267),(172,212),(154,188)],151),
(3,"quiet_sq",(852,451,36),[908,1045,1182,1318],[(352,386),(201,266),(170,214),(132,160)],152),
(3,"noise_sq",(128,963,553),[185,324,463,602],[(929,956),(829,881),(827,874),(810,859)],822)]
# Each tuple lists figure, measure, tick guesses, mean x positions, cap
# neighborhoods and visually read dotted clinical reference, in native pixels.
DOI="10.1121/10.0004244"
HERE=Path(__file__).resolve().parents[1]
MAP12=list(range(1,13)), [250,335,450,604,810,1087,1458,1956,2624,3520,4723,6336,8500]
MAPS=[
    ("FS4",*MAP12), ("HDCIS",*MAP12),
    ("HDCIS",[1,2,3,4,5,7,8,9,11,12],[250,356,506,720,1025,1458,2074,2951,4199,5974,8500]),
    ("HDCIS",[1,2,3,5,7,9,11,12],[250,388,604,938,1458,2265,3520,5470,8500]),
    ("HDCIS",[1,4,8,12],[250,604,1456,3520,8500])]
NOM=[4,8,10,12]

def emit(name,labels,rows,write):
    path=HERE/"results"/(name+".csv")
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator="\n")
    out.writerow(labels.split())
    for row in rows:
        assert len(row)==len(labels.split())
        out.writerow([f"{v:.8f}" if isinstance(v,float) else v for v in row])
    data=buf.getvalue().encode()
    if write:
        path.write_bytes(data)
    assert data==path.read_bytes(),path
    print(name,len(rows),"rows",sha256(data).hexdigest())

def mapping(write):
    rows=[]
    for i,(program,contacts,edges) in enumerate(MAPS,1):
        assert len(edges)==1+len(contacts)==len(set(contacts))+1
        assert edges[0]==250 and edges[-1]==8500 and edges==sorted(set(edges))
        for band,(contact,L,U) in enumerate(zip(contacts,edges,edges[1:]),1):
            rows.append([DOI,2755,1,i,program,len(contacts),band,contact,L,U,
                         "manual diagram transcription","integer labels","template only"])
    emit("templates","doi page figure row strategy nominal band contact low_Hz high_Hz method display status",rows,write)

def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def aggregate_table(name,fields,rows,record):
    # These are acquisition inputs. Only a matching local PDF can refresh them.
    path=HERE/"data"/(name+".csv")
    if record:
        with path.open("w") as out:
            w=csv.writer(out,lineterminator="\n")
            w.writerow(fields.split())
            w.writerows(rows)
    assert [list(map(str,row)) for row in rows]==[list(d.values()) for d in read_csv(path)],path

def acquire(directory,svg,record):
    bars=[]
    for ix,(num,outcome,(x0,z,t),xs,caps,ref) in enumerate(F):
        panel=str(num)+"abcd"[ix%4]
        with Image.open(directory/("pic-%03d.png"%(num-2))) as im:
            assert im.size==(1553,1077 if num==3 else 1145) and im.mode=="L"
            zero,high=[midpoint(im,x0,y,True) for y in (z,t)]
            for n,x,(top,bottom) in zip(NOM,xs,caps):
                a,b=[midpoint(im,x,y) for y in (top,bottom)]
                bars.append([DOI,2755+num,panel,outcome,n,zero,high,x,a,b,ref])
    aggregate_table("bar_coordinates","doi page panel outcome channels y0 y_max x_bar y_top y_bottom y_FS4",bars,record)
    print("28 bar coordinates checked against native PDF rasters.")
    acquire_vector(svg,record)

def raster(values,write):
    inputs=read_csv(HERE/"data/bar_coordinates.csv")
    assert len(inputs)==28
    bars,uncertainty=[],[]
    for ix,(num,outcome,(x0,z,t),xs,caps,ref) in enumerate(F):
        panel=str(num)+"abcd"[ix%4]
        is_sq=num==3
        scale=10 if is_sq else 100
        unit="rating" if is_sq else "percentage points"
        rounding=.05 if is_sq else .5
        block=inputs[ix*4:ix*4+4]
        zero,high=[float(block[0][key]) for key in ("y0","y_max")]
        span=zero-high
        factor=scale/span
        stats={}
        for n,x,(top,bottom),r in zip(NOM,xs,caps,block):
            assert [r[k] for k in ("doi","page","panel","outcome","channels")]==[DOI,str(2755+num),panel,outcome,str(n)]
            assert [float(r[k]) for k in ("y0","y_max","x_bar","y_FS4")]==[zero,high,x,ref]
            a,b=[int(r[k]) if r[k].isdigit() else float(r[k]) for k in ("y_top","y_bottom")]
            assert max(abs(a-top),abs(b-bottom),abs(zero-z),abs(high-t))<=3
            m=(zero-(a+b)/2)*factor
            h=(b-a)/2
            se=h*factor
            assert 0<se<m<scale
            datum=values[outcome,str(n)]
            raw=datum["value"]
            e=3
            gap=abs(m-float(raw))
            tol=2*e*factor
            bars.append([DOI,2755+num,panel,outcome,n,unit,datum["id"],raw,rounding,
                         zero,high,x,a,b,m,se,ref,(zero-ref)*factor,gap,tol,
                         (h-e)*scale/(span+2*e),(h+e)*scale/(span-2*e),
                         gap<=rounding+tol,"aggregate graph estimate"])
            stats[n]=(m,se)
        for low,up in combinations(NOM,2):
            m,s=stats[low]
            v,t=stats[up]
            d=v-m
            a,b=abs(s-t),s+t
            # Raw paired t sensitivity at 95%, 9 df. A covariance
            # necessary bound, independent of the analysis-scale tests.
            q=2.2621571628540993
            rho=(s*s+t*t-(d/q)**2)/(2*s*t)
            uncertainty.append([DOI,2755+num,panel,outcome,low,up,unit,d,a,b,
                                d-q*b,d+q*b,rho,"conditional on graph centers"])
    emit("bars","doi page panel outcome channels unit id printed_mean rounding_halfstep y0 y_max x_bar y_top y_bottom mean_est SEM_est y_FS4 FS4_est abs_gap mean_tol_3px SEM_low_3px SEM_high_3px display_overlap_3px status",bars,write)
    emit("contrasts","doi page panel outcome low high unit graph_change SE_floor SE_ceiling outer95_low outer95_high rho_threshold status",uncertainty,write)
    return bars

def acquire_vector(svg,record):
    centers,axes=[],[]
    for d in re.findall('<path [^>]*? d="(.*?)"',svg):
        kind="".join(re.findall("[A-Z]",d))
        if kind not in ("MCCCC","MLLLZM"):
            continue
        numbers=[float(s) for s in re.findall(r"[0-9.]+",d)]
        X,Y=numbers[::2],numbers[1::2]
        if kind=="MCCCC":
            centers.append(((max(X)+min(X))/2,(max(Y)+min(Y))/2))
        elif 91<max(Y)-min(Y)<100 and max(X)-min(X)<1:
            axes.append((max(Y),min(Y)))
    assert len(centers)==70 and len(axes)==7
    rows=[]
    for i,(zero,high) in enumerate(axes):
        # Native drawing order is column-major. Vertical coordinates point down.
        panel="4"+"acegbdf"[i]
        x,y=zip(*centers[i*10:i*10+10])
        rows.append([DOI,2759,panel,10,zero,high,mean(y),stdev(x),stdev(y),correlation(x,y)])
    aggregate_table("scatter_moments","doi page panel n y0 y_max mean_y sd_x sd_y r_down",rows,record)
    print("Seven vector panels checked, 70 objects including coincident centers.")

def vector(coeffs,bars,write):
    inputs=read_csv(HERE/"data/scatter_moments.csv")
    assert len(inputs)==7
    rows=[]
    for i,g in enumerate(inputs):
        panel="4"+"acegbdf"[i]
        record=coeffs[panel]
        outcome=F[i][1]
        assert [g[k] for k in ("doi","page","panel","n")]==[DOI,"2759",panel,"10"]
        assert record["outcome"]==outcome
        zero,high,my,sx,sy,rd=(float(g[k]) for k in ("y0","y_max","mean_y","sd_x","sd_y","r_down"))
        span=zero-high
        scale=100 if i<4 else 10
        r=-rd
        u=abs(r)
        p=1-(35*u-35*u**3+21*u**5-5*u**7)/16
        # Sensitivity to an arbitrary 0.05 page unit movement per center
        # coordinate. Centering is an orthogonal projection.
        delta=2*sqrt(10)*.05*(1/sx+1/sy)/3
        assert abs(float(record["r"])-r)<.005
        assert abs(float(record["p"])-p)<.002
        avg=(zero-my)*scale/span
        err=sy*scale/span/sqrt(10)
        comp=next(b for b in bars if b[3]==outcome and b[4]==12)
        rows.append([DOI,2759,panel,outcome,12,record["id"],record["r"],record["p"],r,p,
                     abs(p-float(record["p"]))<.0005,delta,comp[5],avg,err,comp[7],
                     comp[14],comp[15],2*.05*scale/span,"aggregate graph estimate"])
    emit("scatter","doi page panel outcome channels id r_label p_label r_est p_est p_inside_display_bin r_tol_0.05pt unit mean_est SEM_est printed_mean bar_mean bar_SEM mean_tol_0.05pt status",rows,write)

def printed_pdf(pdf,entries):
    layout=run(["pdftotext","-layout",str(pdf),"-"],check=True,capture_output=True).stdout.decode()
    pages=layout.strip().split("\f")
    assert len(pages)==12
    for i,page in enumerate(pages):
        assert str(2752+i) in page
    assert all(f"FIG. {i}." in pages[n] for i,n in [(1,3),(2,5),(3,6),(4,7)])
    table=pages[5].split("TABLE II.")[1].split("the co-variate")[0]
    assert "corrected model" in table
    rows=re.findall(r"^(.+?)\s+(3), (35)\s+(\d+\.\d+)\s+(<?0\.\d+)\s+(4 < [0-9, ]+?)\s+(1), (35)\s+(\d+\.\d+)\s+(<?0\.\d+)", table, re.M)
    assert len(rows)==7
    obs=[r for r in entries if r["kind"]=="channel"]
    fields=("df1","df2","F","p")
    assert re.findall(r"^\s*8 < 12\s*$",table,re.M) and re.search(r"AzBio quiet SQ[^\n]+\n +8 < 12",table)
    for r,printed in zip(obs,rows):
        name=r["outcome"]
        dist,=[x for x in entries if x["kind"]=="distance" and x["outcome"]==name]
        assert r["row"]==printed[0],(name,r["row"],printed[0])
        assert tuple(r[k] for k in fields)==printed[1:5]
        assert tuple(dist[k] for k in fields)==printed[6:]
        significant={x["condition"] for x in entries if x["kind"]=="posthoc" and x["outcome"]==name and x["p"]}
        pairs={v+" vs 4" for v in printed[5].split("< ")[1].split(", ")}
        if name=="quiet_sq":
            pairs.add("12 vs 8")
        assert pairs==significant
    # Inspect only aggregate Table I statistics, without printing rows.
    table1=pages[3].split("TABLE I.")[1].split("\nMean ")[0]
    lines=[l.split() for l in table1.splitlines() if re.match(r"^ *\d+ +(?:FLEX28|STANDARD) ",l)]
    assert len(lines)==10
    assert sum(l[1]=="FLEX28" for l in lines)==7
    assert sum("11" in l[2:-4] for l in lines)==5
    moment=read_csv(HERE/"data/distance_moments.csv")
    m=[float(l[-4]) for l in lines]
    assert all(abs(sum(m)-float(r["sum_m"]))<1e-8 and abs(sum(x*x for x in m)-float(r["sum_m2"]))<1e-8 for r in moment)
    print("12 pages, four captions, Table I aggregate checks, 14 Table II tests and 20 pair directions verified.")

def main(pdf=None,write=False,record=False):
    source=HERE/"data/source_A.csv"
    entries=read_csv(source)
    pages=read_csv(HERE/"data/pages.csv")
    assert len(entries)==len(pages)==160
    for i,(a,b) in enumerate(zip(entries,pages),1):
        assert a["id"]==b["id"]==f"A{i:03d}" and a["doi"]==b["doi"]==DOI
        assert a["section"]==b["section"] and a["page"]==b["page"]
        pp=list(map(int,b["page"].split("-")))
        assert all(2752<=j<=2763 for j in pp)
        assert "-".join(str(j-2751) for j in pp)==b["pdf_page"]
        if b["figure_panel"]:
            assert b["figure_page"]=={"1":"2755","2":"2757","3":"2758","4":"2759"}[b["figure_panel"][0]]
        if b["table_page"]:
            assert b["table_page"]=={"I":"2755","II":"2757"}[a["table"]]
    print("160 source entries joined to journal pages.")
    if pdf is not None:
        pdf=pdf.resolve()
        assert sha256(pdf.read_bytes()).hexdigest()=="8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197","Different PDF bytes"
        printed_pdf(pdf,entries)
        with TemporaryDirectory() as temp:
            directory=Path(temp)
            run(["pdfimages","-png","-f","6","-l","7",str(pdf),str(directory/"pic")],check=True)
            out=directory/"graph.svg"
            run(["pdftocairo","-f","8","-l","8","-svg",str(pdf),str(out)],check=True)
            acquire(directory,out.read_text(),record)
    values={(r["outcome"],r["condition"]):r for r in entries if r["kind"]=="mean"}
    coeffs={r["figure"]:r for r in entries if r["kind"]=="pearson12"}
    mapping(write)
    bars=raster(values,write)
    vector(coeffs,bars,write)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser=argparse.ArgumentParser()
    parser.add_argument("--pdf",type=Path)
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--record",action="store_true",help="Regenerate aggregate readings from the supplied PDF")
    args=parser.parse_args()
    assert not args.record or args.pdf
    main(args.pdf,args.write,args.record)
