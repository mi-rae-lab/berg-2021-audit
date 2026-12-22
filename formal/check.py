"""Cheap release consistency check, independent of recompilation or data downloads."""
from csv import DictReader
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path
import re
import tempfile

from mutations import controls
from verify import ALLOWED, LOGS, ROOT, TOOLS, describe, digest


def inspect_registry():
    registry = json.loads((ROOT.parent/'proof_status.json').read_text())
    roots = describe()
    assert registry['count'] == len(roots) == len(registry['roots'])
    assert [item['root'] for item in registry['roots']] == list(roots)
    for item in registry['roots']:
        assert item['direct'] and item['type']
        assert item['axioms'] == ALLOWED
        for key,value in roots[item['root']].items():
            assert item[key] == value
    hashes = json.loads((LOGS/'agreement.json').read_text())
    assert digest(ROOT.parent/'proof_status.json') == hashes['proof_status.json']
    lines = ''.join(f'{n}\n' for n in roots)
    assert hashlib.sha256(lines.encode()).hexdigest() == hashes['roots.txt']
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp)
        (run/'Berg').mkdir()
        for src in (ROOT/'Berg').glob('*.lean'):
            (run/'Berg'/src.name).write_bytes(src.read_bytes())
        count = len(controls(run))
        for f in ['Baseline.lean','Mutants.lean']:
            assert digest(run/f) == hashes[f]
    for build in ['A','B']:
        text = (LOGS/f'build-{build}.log').read_text()
        assert f'$ lake env leanexport Berg -- {" ".join(roots)}\nexit 0' in text
        assert f'{count} matched controls accepted and {count} altered claims rejected.' in text
        errors = re.findall(r'^Mutants.lean:(\d+):\d+: error: Type mismatch',text,re.M)
        assert sorted(map(int,errors))==list(range(4,4+count))
        for tool in TOOLS[3:]:
            assert re.search(rf'^\$ {tool} [^\n]+\nexit 0$',text,re.M)
        for p in sorted((ROOT/'Berg').glob('*.lean')):
            assert f'$ lake env lean -DwarningAsError=true Berg/{p.name}\nexit 0' in text
    print(f'{len(roots)} declared roots match the registry. Both logs cover all six export checks '
          f'and {count} negative controls each.')
    return roots


def check_values(roots):
    with (ROOT.parent/'data/source_B.csv').open() as f:
        data = list(DictReader(f))
    rows = ['cnc','cnc_sq','quiet','quiet_sq','noise','noise_sq','vowels']
    assert [r['outcome'] for r in data] == rows
    common = (ROOT/'Berg/Effect.lean').read_text().split('def common')[1].split('theorem common_iff')[0]
    for r in data:
        name = r['outcome']
        f,e = (100*Fraction(r[key]) for key in ('F','eta'))
        assert f.denominator == e.denominator == 1
        assert f'row {f} {e} r' in common
        d = roots[f'Berg.{name}_decision']['statement_with_hypotheses']
        assert f'¬row {f} {e} (3/35) ∧ interior {f} {e}' in d
        joint = 'Berg.joint'+name.split('_')[0].title()+('SQ' if name.endswith('_sq') else '')
        stmt = roots[joint]['statement_with_hypotheses']
        match = re.search(rf'interior {f} {e} \((\d+/\d+)\) \(4/35\)', stmt)
        assert match
        witness = match[1]
        lower,upper = re.findall(r'(\d+/\d+) < sf35 \(\d+/\d+\) ∧ sf35 \(\d+/\d+\) < (\d+/\d+)',stmt)
        assert stmt.count(f'sf35 ({witness})') == 4
        assert Fraction(lower[1])-Fraction(lower[0]) == Fraction(1,10**24)
        x = Fraction(witness)
        u = 35/(35+4*x)
        squared = u**35 * ((37-35*u)/2)**2
        assert Fraction(lower[0])**2 < squared < Fraction(lower[1])**2
        expected = (0,Fraction('0.001')) if r['p']=='<0.001' else (
            Fraction(r['p'])-Fraction(1,2000),Fraction(r['p'])+Fraction(1,2000))
        assert tuple(map(Fraction,upper))==expected
    print('Seven F, eta and p specifications cross-linked. Recomputed all squared survival certificates exactly.')


def check_figures(roots):
    """Match the two Fig. 3c statements and replay aggregate formulas with fractions."""
    def records(name):
        with (ROOT.parent / name).open() as stream:
            return list(DictReader(stream))

    # All graph-derived output fields checked below use eight decimal places.
    half = Fraction(1, 2 * 10**8)

    def check_value(field, value):
        assert abs(Fraction(field) - value) <= half, (field, value)

    def check_root(field, squared):
        displayed = Fraction(field)
        assert displayed > half
        assert (displayed - half)**2 <= squared <= (displayed + half)**2, (field, squared)

    ledger = records('data/source_A.csv')
    source = {r['id']: r for r in ledger if r['kind'] == 'mean'}
    bars = records('results/bars.csv')
    assert len(bars) == len(source) == 28 and {r['id'] for r in bars} == source.keys()
    axes = {}
    for row in bars:
        key, panel = row['id'], row['panel']
        ref = source[key]
        assert (row['outcome'], row['channels']) == (ref['outcome'], ref['condition'])
        assert panel[0] == ref['figure']
        scale = 100 if panel[0] == '2' else 10
        z,h,a,b = [Fraction(row[f]) for f in ('y0','y_max','y_top','y_bottom')]
        assert h < a < b < z
        assert axes.setdefault(panel, (z,h)) == (z,h)
        k = scale / (z-h)
        mean = k*(z-(a+b)/2)
        check_value(row['mean_est'], mean)
        check_value(row['SEM_est'], k*(b-a)/2)
        printed, step = Fraction(row['printed_mean']), Fraction(row['rounding_halfstep'])
        assert printed == Fraction(ref['value']) and step == Fraction(scale,200)
        lo, hi = printed-step, printed+step
        assert 0 <= lo <= hi <= scale
        # Project onto the closed rounding interval before testing reachability.
        nearest = max(lo, min(hi, mean))
        radius = abs(nearest*(z-h) - scale*(z-(a+b)/2))/(2*scale)
        assert row['display_overlap_3px'] == str(radius <= 3)
        if key in ('A074','A077'):
            assert panel == '3c'
            if key == 'A074':
                # At four the target is the stated scale, independent of the printed mean.
                lo, hi = 1, 10
                name = 'noise_four_radius'
            else:
                name = 'noise_twelve_radius'
            assert mean < lo
            radius = (lo-mean)/(2*k)
            coords = ' '.join(str(q) if q.denominator==1 else f'({q})' for q in (z,h,a,b))
            stmt = ' '.join(roots['Berg.'+name]['statement_with_hypotheses'].split())
            assert stmt.endswith(f'(∃ t, {lo} ≤ t ∧ t ≤ {hi} ∧ barReading {scale} {coords} e t) ↔ {radius} ≤ e')
    print('Checked 28 calibrated means, SEMs and overlap flags. Both Fig. 3c radii match the Lean statements.')

    # Interpret the printed upper endpoint as a whole percentage-point display
    # only for this conditional comparison. No marker counts follow from A145.
    [entry] = [r for r in ledger if r['id'] == 'A145']
    assert (entry['outcome'],entry['condition'],entry['precision']) == ('noise','12 vs 8','1% displayed')
    match = re.fullmatch(r'17%–(\d+)%', entry['raw'])
    assert match
    threshold = Fraction(match[1]) + Fraction(1,2)
    low, high = Fraction('9.5'), Fraction('35.5')
    stmt = ' '.join(roots['Berg.forced_gain_threshold']['statement_with_hypotheses'].split())
    assert f'5 ≤ (Finset.univ.filter fun i => x i ≤ {low}).card' in stmt
    assert f'6 ≤ (Finset.univ.filter fun i => {high} ≤ y i).card' in stmt
    assert stmt.endswith(f'∃ i, {high-low} ≤ y i - x i ∧ {threshold} < y i - x i')
    print('A145 upper endpoint matches the conditional threshold. Marginal counts remain assumptions.')

    moments = records('data/paired_moments.csv')
    pairs = records('results/paired.csv')
    assert len(moments) == 4 and len(pairs) == 12
    assert {r['panel'] for r in moments} == {'2a','2b','2c','2d'}
    lookup = {(r['panel'],r['low'],r['high']): r for r in pairs}
    for r in moments:
        panel = r['panel']
        z,h = axes[panel]
        k = 100/(z-h)
        # Sylvester's criterion for the centered three-setting Gram matrix.
        levels = ('8','10','12')
        sums = {i: Fraction(r['sum_y'+i]) for i in levels}
        diagonal = {i: Fraction(r['sum_sq_y'+i]) for i in levels}
        dots = {(i,j): Fraction(r[f'dot_{i}_{j}']) for i,j in combinations(levels, 2)}
        u,v,w = (diagonal[i]-sums[i]**2/10 for i in levels)
        p,q,s = (dots[i,j]-sums[i]*sums[j]/10 for i,j in combinations(levels, 2))
        assert u > 0 and u*v-p**2 > 0 and u*v*w+2*p*q*s-u*s**2-v*q**2-w*p**2 > 0
        for i,j in combinations(levels, 2):
            row = lookup[panel,i,j]
            assert row['outcome'] == r['outcome'] and row['n'] == r['n'] == '10'
            a,b = sums[i],sums[j]
            aa,bb,ab = diagonal[i],diagonal[j],dots[i,j]
            # Downward ordinates reverse the gain sign, but preserve covariance.
            check_value(row['low_mean'], k*(z-a/10))
            check_value(row['high_mean'], k*(z-b/10))
            check_value(row['gain'], k*(a-b)/10)
            var = k**2/9 * (aa+bb-2*ab-(a-b)**2/10)
            check_root(row['SD'], var)
            check_root(row['SE'], var/10)
            cross = ab-a*b/10
            check_value(row['covariance'], k**2 * cross/9)
            assert Fraction(row['rho']) * cross > 0
            check_root(abs(Fraction(row['rho'])), cross**2/((aa-a*a/10)*(bb-b*b/10)))
    print('Checked four positive definite centered Gram matrices and 12 paired contrasts with exact fractions.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('This check requires enabled assertions')
    registry = inspect_registry()
    check_values(registry)
    check_figures(registry)
