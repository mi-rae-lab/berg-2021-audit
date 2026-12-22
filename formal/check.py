"""Cheap release consistency check, independent of recompilation or data downloads."""
from csv import DictReader
from fractions import Fraction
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


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('This check requires enabled assertions')
    check_values(inspect_registry())
