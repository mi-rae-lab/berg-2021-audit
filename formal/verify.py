"""Build in two scratch directories. Record or check the theorem registry and exports."""
from pathlib import Path
import argparse, concurrent.futures as cf, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from mutations import controls

ROOT = Path(__file__).resolve().parent
LOGS = ROOT/'verification'
LEAN = '6be762c4573d467cf3159beda61a8e74cc269a36'
MATHLIB = '58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf'
TOOLS = ['lean','lake','leanexport','leanchecker','leanchecker-paranoid','lean4lean','nanoda_bin','con-ron','con-leche']
ALLOWED = ['Classical.choice','Quot.sound','propext']


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def textjson(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n'


def check_environment(cache, record):
    assert sys.flags.optimize == 0 and sys.version_info[:3] == (3,14,4) and sys.implementation.name == 'cpython'
    assert (ROOT/'lean-toolchain').read_text().strip() == 'leanprover/lean4:v4.37.1'
    if cache:
        prefix = cache/'lean-4.37.1-linux'
        os.environ['LEAN_SYSROOT'] = str(prefix.resolve())
        os.environ['PATH'] = str(prefix/'bin') + os.pathsep + os.environ['PATH']
    else:
        prefix = Path(subprocess.check_output(['lean','--print-prefix'], text=True).strip())
    os.environ.pop('LEAN_PATH', None)
    os.environ['LEAN_NUM_THREADS'] = '8'
    assert subprocess.check_output(['lean','--githash'], text=True).strip() == LEAN
    hashes = {name:digest(prefix/'bin'/name) for name in TOOLS}
    assert len(hashes) == 9
    pinned = json.loads((ROOT/'lake-manifest.json').read_text())['packages']
    assert len(pinned)==9 and pinned[0]['rev']==MATHLIB
    lock = LOGS/'environment.json'
    if record:
        assert cache
        obj = dict(tools=hashes, python=digest(Path(sys.executable)), system=sys.version,
                   lean_git=LEAN, required_commits={p['name']:p['rev'] for p in pinned})
    else:
        obj = json.loads(lock.read_text())
        assert obj['tools'] == hashes and obj['required_commits']=={p['name']:p['rev'] for p in pinned}
    if cache:
        libs = [cache/'mathlib4-4.37.1', cache/'packages']
        actual = json.loads((libs[0]/'lake-manifest.json').read_text())['packages']
        assert {p['name']:p['rev'] for p in actual} == {p['name']:p['rev'] for p in pinned[1:]}
        h = hashlib.sha256()
        n = 0
        for p in sorted(p for lib in libs for p in lib.rglob('*') if p.is_file()
                        and not {'.git','.lake','__pycache__'}.intersection(p.relative_to(lib).parts)):
            h.update(f'{digest(p)}  {p.relative_to(cache)}\n'.encode())
            n += 1
        if record:
            obj.update(source_files=n, source_manifest_sha256=h.hexdigest())
            lock.write_text(textjson(obj))
        assert n==obj['source_files'] and h.hexdigest()==obj['source_manifest_sha256']
    return prefix


def describe():
    roots = {}
    for path in sorted((ROOT/'Berg').glob('*.lean')):
        src = path.read_text()
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|extern)\b',src)
        for m in re.finditer(r'^theorem (\w+)\s+(.*?)\s*:= by',src,re.M|re.S):
            name = 'Berg.'+m[1]
            assert name not in roots
            link = 'Table II and section III, channel tests'
            if path.stem=='Law':
                link = 'Section III and Table II, univariate F(3,35) and alternative F(4,35) references'
            if path.stem=='Wilks':
                link = 'Section III, multivariate channel test and competing effect definitions'
            if path.stem in ('Identification','Three'):
                link = 'Table II and section III, vowel p and shared integer df'
            if path.stem=='Figures':
                link = {
                    'forced_gain': 'Figure 2c and IV.A, marginal counts for any matching of ten pairs',
                    'forced_gain_threshold': 'Figure 2c and IV.A, conditional 12 vs 8 noise gain in percentage points (A145)',
                    'bar_reading_iff': 'Figures 2 and 3, linear calibration of tick and cap positions',
                    'noise_twelve_radius': 'Figure 3c and III.C, rating bin at nominal twelve (A077)',
                    'noise_four_radius': 'Figure 3c, II.B and III.C, scale floor at four (A074)',
                    'trace_variance': 'Figure 2, ten complete matched traces and sample variance',
                    'trace_gain_moments': 'Figure 2, gain moments from matched vertical coordinates',
                    'trace_sd_bounds': 'Figures 2 and 3, paired uncertainty from marginal dispersions',
                    'trace_error_bounds': 'Figure 2, entrywise reading error with pairing fixed',
                }[m[1]]
            if path.stem=='Design':
                link = 'Sections II and III, repeated maps and conditional error df'
                if m[1] in ('heterogeneity','separate_equivalence','paired_variance','scatter_psd'):
                    link = 'Sections III and IV, paired uncertainty and saturation'
            roots[name] = dict(source='formal/'+str(path.relative_to(ROOT)), line=src.count('\n',0,m.start())+1,
                               statement_with_hypotheses=m[0][:-5].strip(), target=link)
    return roots


def replay(at, tools, run):
    export = at/'export.ndjson'
    with export.open() as f:
        meta = json.loads(f.readline())['meta']
    assert meta['lean']==dict(githash=LEAN,version='4.37.1') and meta['format']['version']=='3.1.0'
    cfg = dict(export_file_path=str(export), use_stdin=False, num_threads=4, nat_extension=True,
               string_extension=True, unpermitted_axiom_hard_error=True, permitted_axioms=ALLOWED)
    (at/'checker.json').write_text(textjson(cfg))
    arguments = [['--from-export',export.name],['--from-export',export.name],['--import',export.name],
                 ['checker.json'],[export.name],[export.name]]
    cmds = [[str(tools/'bin'/name),*args] for name,args in zip(TOOLS[3:],arguments,strict=True)]
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(run,cmds))


def compile_project(at, cache, tools, roots):
    at.mkdir()
    shutil.copytree(ROOT/'Berg', at/'Berg')
    for f in ['Berg.lean','Inventory.lean','lean-toolchain']:
        shutil.copyfile(ROOT/f, at/f)
    for f in ['lake-manifest.json','lakefile.toml']:
        shutil.copyfile((ROOT/'offline' if cache else ROOT)/f, at/f)
    if cache:
        (at/'.lean-local').symlink_to(cache, target_is_directory=True)
    (at/'roots.txt').write_text(''.join(n+'\n' for n in roots))
    lines = []
    def run(args, target=None, code=0):
        with (at/target).open('wb') if target else tempfile.TemporaryFile() as out:
            p = subprocess.run(args,cwd=at,stdout=out,stderr=subprocess.PIPE)
            log = p.stderr.decode()
            if target is None:
                out.seek(0)
                log += out.read().decode()
        cmd = ' '.join([Path(args[0]).name,*args[1:]])
        msg = f'$ {cmd}\nexit {p.returncode}\n{log}'.replace(str(at),'.')
        lines.append(msg)
        if p.returncode != code:
            raise RuntimeError(msg)
        return log
    for cmd in ['lean --version','lake --version','lake build Berg','lake env leanchecker --verbose Berg']:
        run(cmd.split())
    for f in sorted((at/'Berg').glob('*.lean')) + [at/'Berg.lean']:
        run(['lake','env','lean','-DwarningAsError=true',str(f.relative_to(at))])
    run(['lake','env','lean','-DwarningAsError=true','Inventory.lean'],'inventory.jsonl')
    entries = list(map(json.loads,(at/'inventory.jsonl').read_text().splitlines()))
    assert [t['root'] for t in entries] == list(roots)
    for entry in entries:
        assert set(entry['axioms']).issubset(ALLOWED) and entry['direct']
        entry.update(roots[entry['root']])
    registry = dict(doi='10.1121/10.0004244', status='Formally Verified', count=len(entries),
                    scope='Lean propositions only. No empirical certification.', roots=entries)
    (at/'proof_status.json').write_text(textjson(registry))
    changed = controls(at)
    run(['lake','env','lean','Baseline.lean'])
    log = run(['lake','env','lean','Mutants.lean'],code=1)
    rejected = re.findall(r'^Mutants.lean:(\d+):\d+: error: Type mismatch',log,re.M)
    assert sorted(map(int,rejected)) == changed, log
    run(['lake','env','leanexport','Berg','--',*roots], 'export.ndjson')
    replay(at,tools,run)
    lines.append(f'{len(changed)} matched controls accepted and {len(changed)} altered claims rejected.\n')
    (at/'build.log').write_text('\n'.join(lines))


def main():
    if not __debug__:
        raise RuntimeError('Do not disable Python assertions')
    parser = argparse.ArgumentParser()
    parser.add_argument('--cache',type=Path,help='Offline Lean, Mathlib and packages directory')
    parser.add_argument('--record',action='store_true',help='Regenerate release evidence')
    parser.add_argument('--out',type=Path,help='Keep build artifacts in a new directory')
    args = parser.parse_args()
    cache = args.cache.resolve(strict=True) if args.cache else None
    tools = check_environment(cache,args.record)
    roots = describe()
    with tempfile.TemporaryDirectory() as scratch:
        out = args.out.resolve() if args.out else Path(scratch)
        if args.out:
            out.mkdir()
        builds = [out/'A', out/'B']
        with cf.ThreadPoolExecutor(2) as pool:
            print(f'Building A and B with {len(roots)} public theorems',flush=True)
            tasks = [pool.submit(compile_project,at,cache,tools,roots) for at in builds]
            for task in tasks:
                task.result()
        equality = {}
        for file in ['inventory.jsonl','roots.txt','proof_status.json','export.ndjson','Mutants.lean','Baseline.lean']:
            a,b = (digest(p/file) for p in builds)
            assert a==b, file
            equality[file] = a
        if args.record:
            for at in builds:
                shutil.copyfile(at/'build.log', LOGS/f'build-{at.name}.log')
            shutil.copyfile(builds[0]/'proof_status.json', ROOT.parent/'proof_status.json')
            (LOGS/'agreement.json').write_text(textjson(equality))
        assert (LOGS/'agreement.json').read_text() == textjson(equality)
        assert digest(ROOT.parent/'proof_status.json')==equality['proof_status.json']
        print('Both exports, registries and controls agree. Six checker exits zero per export.')
        print(textjson(equality))


if __name__ == '__main__':
    main()
