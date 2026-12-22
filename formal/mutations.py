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
        ('Module.finrank ℝ (Submodule.span ℝ (Set.range blocked)) = 13', 'blocked_rank', '13', '5'),
        ('∀ e : ℝ, (∃ t, 67/20 ≤ t ∧ t ≤ 69/20 ∧ '
         'barReading 10 (1925/2) (1107/2) 810 (1717/2) e t) ↔ 1753/400 ≤ e',
         'noise_twelve_radius', '1753/400', '1752/400'),
        ('∀ e : ℝ, (∃ t, 1 ≤ t ∧ t ≤ 10 ∧ '
         'barReading 10 (1925/2) (1107/2) 929 956 e t) ↔ 209/20 ≤ e',
         'noise_four_radius', '209/20', '210/20'),
        ('∀ x : Listener → ℝ, 9 * traceSD x ^ 2 = (∑ i, x i ^ 2) - (∑ i, x i)^2/10',
         'trace_variance', '9 *', '10 *'),
        ('∀ (x y : Listener → ℝ) (k : ℝ), traceSD (fun i => k * (y i - x i)) ^ 2 = '
         'k^2/9 * ((∑ i, x i^2) + (∑ i, y i^2) - 2*(∑ i, x i * y i) - ((∑ i, y i) - (∑ i, x i))^2/10)',
         'fun x y k => (trace_gain_moments x y k).2', '- 2*', '+ 2*'),
        ('∀ x y : Listener → ℝ, |traceSD x - traceSD y| ≤ traceSD (fun i => y i - x i) ∧ '
         'traceSD (fun i => y i - x i) ≤ traceSD x + traceSD y',
         'trace_sd_bounds', '≤ traceSD x +', '≥ traceSD x +'),
        ('∀ (x y : Listener → ℝ) {b : ℝ}, 0 ≤ b → (∀ i, |y i - x i| ≤ b) → '
         '|traceMean y - traceMean x| ≤ b ∧ |traceSD x - traceSD y| ≤ b * Real.sqrt (10/9)',
         'trace_error_bounds', '10/9', '9/10'),
        ('∀ (x y : Listener → ℝ) (L H : ℝ), 5 ≤ (Finset.univ.filter fun i => x i ≤ L).card → '
         '6 ≤ (Finset.univ.filter fun i => H ≤ y i).card → ∃ i, H - L ≤ y i - x i',
         'forced_gain', '6 ≤', '5 ≤'),
        ('∀ x y : Listener → ℝ, 5 ≤ (Finset.univ.filter fun i => x i ≤ 19/2).card → '
         '6 ≤ (Finset.univ.filter fun i => 71/2 ≤ y i).card → ∃ i, 26 ≤ y i - x i ∧ 51/2 < y i - x i',
         'forced_gain_threshold', '51/2', '53/2')]:
        cases.append((body, body.replace(old, new), proof))
    assert len(cases) == 58
    for mode in (0, 1):
        code = ['import Berg', 'open Berg', 'set_option maxErrors 100']
        for case in cases:
            assert case[0] != case[1]
            code.append('example : ' + case[mode] + ' := ' + case[2])
        (at/('Baseline.lean','Mutants.lean')[mode]).write_text('\n'.join(code)+'\n')
    return list(range(4, 4+len(cases)))
