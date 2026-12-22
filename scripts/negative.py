"""Reject altered sources, assumptions, results and integrity claims in disposable copies."""
import hashlib,shutil,sys,tempfile,subprocess as sp
from pathlib import Path
from audit import compare,read
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parents[1]
rows=read('data/source_A.csv'); b=read('data/source_B.csv')
compare(rows,b)
for key in ['F','p','df1','df2','eta_p2','value','r']:
    n=0
    for idx,r in enumerate(rows):
        if not r[key] or r['kind'] not in ['channel','distance','mean','pearson12','pearson_gain','posthoc','wilks']:continue
        alt=rows.copy()
        alt[idx]={**r,key:'0.999'}
        try:compare(alt,b)
        except AssertionError:n+=1
        else:raise RuntimeError((idx,key))
    assert n>0
    print(key,n,'changes rejected by the cross-extraction comparison')
with tempfile.TemporaryDirectory() as d:
    dst=Path(d)
    for name in ['scripts','data','results','figures']:
        shutil.copytree(base/name,dst/name)
    for name,before,after,title in [
        ('scripts/models.py','-.00572326 .06051798 .26889678','0 0 0','orthogonal covariate'),
        ('scripts/models.py','".406"','".20"','residual covariance'),
        ('scripts/models.py','14.584','14.580','boundary witness'),
        ('scripts/audit.py','10**len(s.split','11**len(s.split','rounding width'),
        ('results/models_pairs.csv','I,CNC,','I,altered,','result CSV')]:
        path=dst/name
        data=path.read_text()
        assert before in data
        path.write_text(data.replace(before,after,1))
        test='scripts/audit.py' if name.endswith('audit.py') else 'scripts/models.py'
        p=sp.run([sys.executable,'-B',test],cwd=dst,capture_output=True,text=True)
        assert p.returncode==1 and 'AssertionError' in p.stderr,p.stderr
        path.write_text(data)
        print(title,'rejected, exit',p.returncode)
    raw=dst/'data/source_B.csv'
    raw.write_text(raw.read_text().replace(',32,60,65,74,',',32,61,65,74,'))
    proc=sp.run([sys.executable,'-B','scripts/figures.py'],cwd=dst,capture_output=True)
    assert proc.returncode==1 and b'AssertionError' in proc.stderr
    print('Graph input rejected before drawing, exit',proc.returncode)
    img=dst/'figures/effect.svg'
    sums=dst/'test.sha256'
    sums.write_text(hashlib.sha256(img.read_bytes()).hexdigest()+'  figures/effect.svg\n')
    def check():
        return sp.run(['sha256sum','-c','test.sha256'],cwd=dst,capture_output=True).returncode
    assert check()==0
    orig=img.read_bytes()
    img.write_bytes(orig+b' ')
    assert check()==1
    img.write_bytes(orig)
    sums.write_text('0'*64+sums.read_text()[64:])
    assert check()==1
    print('SVG byte change and digest substitution both rejected, exit 1')
