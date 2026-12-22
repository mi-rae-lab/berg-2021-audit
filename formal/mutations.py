"""Matched true and altered applications of public Lean proofs."""
from pathlib import Path
import re


def controls(at):
    cases = []
    for match in re.finditer(r'^theorem (\w+_decision) : (.*) := by$', (at/'Berg/Effect.lean').read_text(), re.M):
        name, body = match.groups()
        f, e = map(int, re.search(r'interior (\d+) (\d+) ', body).groups())
        for before, after in [('(3/35)', '(4/35)'), ('(4/35)', '(3/35)'),
                              (f'interior {f} ', f'interior {f+1} '), (f' {e} (', f' {e+1} (')]:
            cases.append((body, body.replace(before, after), name))
    for match in re.finditer(r'^theorem (joint\w+) :\s+(.*?) := by', (at/'Berg/Tail.lean').read_text(), re.M | re.S):
        name, body = match.groups()
        body = ' '.join(body.split())
        cases.append((body, body.replace(' < sf35', ' > sf35', 1), name))
        cases.append((body, re.sub(r'< \d+/\d+$', '< 0', body), name))
    for body, proof, old, new in [
        ('17/2000 < sf3 (407/100)', 'vowelPExcluded (by norm_num) (by norm_num)', '<', '>'),
        ('405/1000 < share (278/100) (21/84)',
         'wilks_F_share (by norm_num) (by norm_num) (by norm_num)', '<', '>'),
        ('83822/1000 < raoError ∧ raoError < 83824/1000', 'rao_df.2.2', '83824', '83820'),
        ('8*4 < (35:ℕ) ∧ 35 < 9*4',
         'ratio_bounds (m := 4) (n := 35) (by norm_num) (by norm_num) ((common_integer (by norm_num : 0 < 4)).mpr rfl)',
         '9*4', '8*4'),
        ('share (1458/100) (4/35) < 125/200', 'quiet_sq_center', '<', '>'),
        ('common ((4:ℕ)/35) ↔ (4:ℕ) = 4', 'common_integer (m := 4) (by norm_num)', '= 4', '= 3'),
        ('common (4/35) ↔ 1000/8751 ≤ (4:ℝ)/35 ∧ (4:ℝ)/35 ≤ 4200/36613',
         'common_iff (r := 4/35) (by norm_num)', '1000/', '1001/'),
        ('Module.finrank ℝ (Submodule.span ℝ (Set.range blocked)) = 13', 'blocked_rank', '13', '5')]:
        cases.append((body, body.replace(old, new), proof))
    assert len(cases) == 50
    for mode in (0, 1):
        code = ['import Berg', 'open Berg', 'set_option maxErrors 100']
        for case in cases:
            assert case[0] != case[1]
            code.append('example : ' + case[mode] + ' := ' + case[2])
        (at/('Baseline.lean','Mutants.lean')[mode]).write_text('\n'.join(code)+'\n')
    return list(range(4, 4+len(cases)))
