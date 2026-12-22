"""Offline verification of the frozen tree, numerical replay and optional full proofs."""
import argparse,csv,hashlib,importlib.metadata as md,os,re,shutil,subprocess as sp,sys,tempfile
from pathlib import Path
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parent
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def check_hashes():
    names=set()
    for line in (root/'SHA256SUMS').read_text().splitlines():
        expected,rel=line.split('  ',1)
        p=root/rel
        assert rel not in names and p.is_file() and not p.is_symlink() and digest(p)==expected,rel
        names.add(rel)
    return names
def inputs(names):
    assert sys.implementation.name=='cpython' and sys.version_info[:3]==(3,14,4)
    for line in (root/'requirements.txt').read_text().splitlines():
        key,val=line.split('==')
        assert md.version(key)==val,key
    assert (root/'verification/plan.sha256').read_text().strip()==digest(root/'PROTOCOL.md')+'  PROTOCOL.md'
    links=0
    for doc in root.glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            if dest.startswith(('http:','https:','#')):continue
            assert (root/dest.split('#')[0]).exists(),(doc.name,dest)
            links+=1
    pictures=list((root/'figures').glob('*.svg'))
    assert len(pictures)==6
    for svg in pictures:
        tags=ET.parse(svg)
        for node in tags.iter():
            assert not node.tag.endswith(('script','foreignObject','image'))
            for k,v in node.attrib.items():
                if k.endswith('href'):assert v.startswith('#')
    print('Environment pins, plan digest,',links,'local document references and six standalone SVGs checked.',flush=True)
    for p in (root/s for s in names if s.endswith(".csv")):
        with p.open(newline='') as fp:
            rows=list(csv.reader(fp))
        assert len(rows)>1 and all(len(row)==len(rows[0]) for row in rows),p.name
def execute(args):
    names=check_hashes()
    print(len(names),'checksums matched.',flush=True)
    inputs(names)
    with tempfile.TemporaryDirectory() as tmp:
        temp=Path(tmp)
        env=dict(os.environ,MPLCONFIGDIR=str(temp/'mpl'),PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1')
        for folder in ['data','scripts','figures','results']:
            shutil.copytree(root/folder,temp/folder)
        for name in ['reviewer_A','audit','sensitivity','models','model_search','figures','negative']:
            print('Running',name,flush=True)
            sp.run([sys.executable,'-B','scripts/'+name+'.py'],cwd=temp,env=env,check=True)
        for name in ('pdf_figures','paired','distance','recheck','triangulate','reader_checks',
                     'check_aggregates','shared_axis','crossplot','graph_negative'):
            extra=['data/source_A.csv'] if name=='distance' else []
            print('Running',name,flush=True)
            sp.run([sys.executable,'-B','scripts/'+name+'.py',*extra],cwd=temp,env=env,check=True)
        if args.pdf:
            file=args.pdf.resolve(strict=True)
            for name,extra in [('pdf_figures',['--pdf',file]),('diagnostic',[file]),
                               ('sq_strokes',[file,'--bars','results/bars.csv'])]:
                print('Checking supplied PDF with',name,flush=True)
                sp.run([sys.executable,'-B','scripts/'+name+'.py',*extra],cwd=temp,env=env,check=True)
            print('Source PDF verification passed.',flush=True)
        else:
            print('Source PDF omitted. Checked archived aggregate inputs only.',flush=True)
        count=0
        for folder in ['results','figures']:
            for path in (root/folder).iterdir():
                assert path.read_bytes()==(temp/folder/path.name).read_bytes(),path
                count+=1
        print(count,'calculated files byte-identical.',flush=True)
    sp.run([sys.executable,'-B','formal/check.py'],cwd=root,check=True)
    if args.r:sp.run(['Rscript','--vanilla','scripts/reference.R'],cwd=root,check=True)
    if args.full:
        cmd=[sys.executable,'-B','verify.py']
        if args.cache:cmd+=['--cache',str(args.cache.resolve())]
        sp.run(cmd,cwd=root/'formal',check=True)
    assert names==check_hashes()
    print('Integrity and selected checks passed. Full Lean rebuild:',args.full,'R replay:',args.r)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    ap=argparse.ArgumentParser()
    ap.add_argument('--pdf',type=Path,help='Matching local journal PDF for direct page, raster and vector checks')
    ap.add_argument('--cache',type=Path)
    ap.add_argument('--full',action='store_true')
    ap.add_argument('--r',action='store_true')
    execute(ap.parse_args())
