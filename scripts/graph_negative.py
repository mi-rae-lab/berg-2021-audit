"""Run v1.1.0 corruption checks in disposable copies without altering the source tree."""
import csv
import sys
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
from subprocess import run
from tempfile import TemporaryDirectory

BASE=Path(__file__).resolve().parents[1]
# Input, zero-based data row, field, substituted value, script.
CASES=[
    ("data/pages.csv",0,"page","2755","pdf_figures"),
    ("data/bar_coordinates.csv",27,"y_top","806","pdf_figures"),
    ("data/scatter_moments.csv",4,"r_down","0.30","pdf_figures"),
    ("data/paired_moments.csv",1,"dot_10_12","0","paired"),
    ("data/distance_moments.csv",0,"dot_m_y10","2273","distance"),
    ("data/alt-paired.csv",1,"sd_gain_pp","10","recheck"),
    ("data/sq_strokes.csv",11,"stroke_mean","3.4","triangulate"),
    ("data/reader/count_evidence.csv",1,"start_at_or_below","4","reader_checks"),
    ("results/distance.csv",1,"graph_condition","12-10","crossplot"),
    ("results/paired.csv",1,"nominal_p","0.5","paired"),
    ("results/radii.csv",27,"radius_ratio","4","recheck"),
    ("results/shared_axis.csv",4,"radius_exact_px","4","shared_axis"),
    ("results/scatter_witness.csv",4,"vertical_L2_shift_pt","0.2","recheck"),
    ("figures/crosschecks.svg",None,"graphic bytes",None,"crossplot"),
    ("figures/paired.svg",None,"graphic bytes",None,"paired"),
    ("wrong.pdf",None,"wrong PDF bytes",None,"pdf_figures")]

def test(case):
    name,index,key,value,script=case
    with TemporaryDirectory() as d:
        dst=Path(d)
        for folder in ("data","scripts","results","figures"):
            shutil.copytree(BASE/folder,dst/folder)
        p=dst/name
        extra=[]
        if name=="wrong.pdf":
            p.write_bytes(b"Deliberate invalid input")
            extra=["--pdf",name]
        elif index is None:
            p.write_bytes(p.read_bytes()+b" ")
        else:
            with p.open(newline="") as src:
                rows=list(csv.reader(src))
            col=rows[0].index(key)
            assert rows[index+1][col]!=value
            rows[index+1][col]=value
            with p.open("w",newline="") as out:
                csv.writer(out,lineterminator="\n").writerows(rows)
        if script=="distance":
            extra=["data/source_A.csv"]
        child=run([sys.executable,"-B","scripts/"+script+".py",*extra],
                  cwd=dst,capture_output=True,text=True,
                  env=dict(os.environ,OPENBLAS_NUM_THREADS="1"))
        assert child.returncode==1 and "AssertionError" in child.stderr, (case,child.stderr)
        if name=="wrong.pdf":
            assert "Different PDF bytes" in child.stderr
        return f"Rejected {name} / {key} via {script}, exit 1"

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    with ThreadPoolExecutor(4) as pool:
        for result in pool.map(test,CASES):
            print(result)
