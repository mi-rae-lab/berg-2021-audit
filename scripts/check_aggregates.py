"""Run with Python 3 from any directory. No row-level inputs or packages needed."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "data/reader"


def read(name):
    with (HERE / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def equal(actual, expected):
    if abs(float(actual) - expected) > 0.00002:
        raise ValueError('An aggregate check failed')


def check():
    rows = read('count_evidence.csv')
    comparisons = read('thresholds.csv')
    changes = read('changes.csv')
    correlations = read('distance.csv')
    errors = {'nominal': 0, 'half_pp': .5, 'three_px': 300/482, 'one_pp': 1}
    equal(len(rows), 4)
    equal(len(comparisons), 32)
    equal(len(changes), 8)
    equal(len(correlations), 8)
    for row in rows:
        key = row['scenario']
        e = errors[key]
        equal(row['per_score_error_pp'], e)
        n = int(row['n'])
        forced = max(0, int(row['start_at_or_below']) + int(row['end_at_or_above']) - n)
        equal(row['forced_overlap_n'], forced)
        if not forced:
            raise ValueError('No forced overlap')
        minimum = float(row['end_cutoff_pct']) - float(row['start_cutoff_pct']) - 2*e
        equal(row['min_gain_in_overlap_pp'], minimum)
        if row['excludes_25pp_rounded_to_nearest'] != str(minimum > 25.5):
            raise ValueError('Rounding check failed')
        noise = next(t for t in comparisons if t['scenario'] == key
                     and t['start'] == '8' and t['panel'] == row['panel'])
        equal(noise['ordered_max_gain_low_pp'], minimum)
    for t in comparisons:
        c = next(c for c in changes if c['panel'] == t['panel'] and c['start'] == t['start'])
        e = errors[t['scenario']]
        equal(t['per_score_error_pp'], e)
        equal(float(c['end_mean_pct']) - float(c['start_mean_pct']), float(c['change_mean_pp']))
        for label, direction in [('low', -1), ('high', 1)]:
            equal(t['fixed_max_gain_' + label + '_pp'], float(c['max_gain_ge10pp']) + 2*direction*e)
            equal(t['ordered_max_gain_' + label + '_pp'], float(c['min_possible_max_gain_pp']) + 2*direction*e)
        if t['start'] == '8':
            equal(t['any_test_gain_count_min'], 9)
            equal(t['any_test_gain_count_max'], 9)
        if e == 0:
            equal(t['gain_count_min'], int(c['gain_ge10pp']))
            equal(t['gain_count_max'], int(c['gain_ge10pp']))
    for baseline, target in [('8', .334), ('10', .033)]:
        group = [r for r in correlations if r['start'] == baseline]
        gap = sum(abs(float(r['published_r_8_to_12']) - float(r['change_r'])) for r in group)
        equal(round(gap / len(group), 3), target)
    print('Aggregate overlap, uncertainty, mean change, and correlation-gap checks passed.')


if __name__ == '__main__':
    check()
