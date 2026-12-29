# -*- coding: utf-8 -*-
"""
PHR 定向升级第 2 项：不确定性量化与测量误差预算（R-02，2026-12-29）
- 主要百分比变化：Poisson 蒙特卡洛区间 + 解析对数比区间校验
- 类别贡献分解：Poisson 蒙特卡洛贡献份额区间
- 工程石材硅肺双口径差异：精确 Poisson 区间、比例 Clopper-Pearson/Wilson 区间、差值蒙特卡洛
- THORS06 2023-2025 物质行 22 例差：对结论影响的情境上界
- 18 个 SWORD 国家单元格抑制情形区间边界
全部随机种子固定，所有输入数字有断言，输出 JSON 与 CSV。
"""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

ROOT = Path(r'C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线')
STAGE1 = ROOT / '阶段1-B-THOR职业病监测审计'
STAGE2 = ROOT / '阶段2-B-THOR职业病监测审计'
OUT = ROOT / '阶段3-B-THOR职业病监测审计' / 'PHR改投_20261229'
OUT.mkdir(parents=True, exist_ok=True)

SEED = 20261229
N = 200_000
rng = np.random.default_rng(SEED)
Z = stats.norm.ppf(0.975)

assertions = []
def check(name, cond, detail=''):
    assertions.append({'name': name, 'passed': bool(cond), 'detail': detail})
    if not cond:
        raise AssertionError(f'{name} FAILED: {detail}')

# ---------- load ----------
annual = pd.read_csv(STAGE2 / 'annual_panel.csv')
catp = pd.read_csv(STAGE2 / 'category_panel.csv')
country = pd.read_csv(STAGE2 / 'country_panel.csv')
silicosis = pd.read_csv(STAGE2 / 'silicosis_panel.csv')
three_year = pd.read_csv(STAGE2 / 'three_year_panel.csv')

def get_annual(series, year, col):
    row = annual[(annual.series == series) & (annual.year == year)]
    assert len(row) == 1
    return int(row.iloc[0][col])

# input assertions (headline counts quoted in v2.1 manuscript)
check('sword_2019_diag', get_annual('sword', 2019, 'diagnoses') == 1216, '1216')
check('sword_2020_diag', get_annual('sword', 2020, 'diagnoses') == 443, '443')
check('sword_2025_diag', get_annual('sword', 2025, 'diagnoses') == 544, '544')
check('sword_2019_ind', get_annual('sword', 2019, 'individuals') == 1108, '1108')
check('sword_2020_ind', get_annual('sword', 2020, 'individuals') == 385, '385')
check('sword_2025_ind', get_annual('sword', 2025, 'individuals') == 504, '504')
check('epiderm_2019_diag', get_annual('epiderm', 2019, 'diagnoses') == 1019, '1019')
check('epiderm_2020_diag', get_annual('epiderm', 2020, 'diagnoses') == 361, '361')
check('epiderm_2025_diag', get_annual('epiderm', 2025, 'diagnoses') == 273, '273')
check('epiderm_2019_ind', get_annual('epiderm', 2019, 'individuals') == 1016, '1016')
check('epiderm_2020_ind', get_annual('epiderm', 2020, 'individuals') == 358, '358')
check('epiderm_2025_ind', get_annual('epiderm', 2025, 'individuals') == 259, '259')

# ---------- analytic Poisson log-ratio band ----------
def poisson_band(a, b):
    est = (b / a - 1.0) * 100.0
    lr = math.log(b / a)
    se = math.sqrt(1.0 / a + 1.0 / b)
    lo = (math.exp(lr - Z * se) - 1.0) * 100.0
    hi = (math.exp(lr + Z * se) - 1.0) * 100.0
    return round(est, 2), round(lo, 2), round(hi, 2)

headline = [
    ('sword', 2019, 2020, 'diagnoses', -63.57, -67.32, -59.38),
    ('sword', 2019, 2025, 'diagnoses', -55.26, -59.56, -50.50),
    ('sword', 2020, 2025, 'diagnoses', 22.80, 8.32, 39.21),
    ('epiderm', 2019, 2020, 'diagnoses', -64.57, -68.58, -60.05),
    ('epiderm', 2019, 2025, 'diagnoses', -73.21, -76.56, -69.38),
    ('epiderm', 2020, 2025, 'diagnoses', -24.38, -35.38, -11.50),
]
for s, y0, y1, col, pe, plo, phi in headline:
    a = get_annual(s, y0, col)
    b = get_annual(s, y1, col)
    est, lo, hi = poisson_band(a, b)
    check(f'analytic_band_{s}_{y0}_{y1}', abs(est - pe) <= 0.05 and abs(lo - plo) <= 0.10 and abs(hi - phi) <= 0.10,
          f'computed {est} ({lo}, {hi}) vs manuscript {pe} ({plo}, {phi})')

# ---------- 1. Monte Carlo percentage changes ----------
change_rows = []
specs = [('sword', 'diagnoses', 'SWORD diagnoses 诊断数'),
         ('sword', 'individuals', 'SWORD individuals 人数'),
         ('epiderm', 'diagnoses', 'EPIDERM diagnoses 诊断数'),
         ('epiderm', 'individuals', 'EPIDERM individuals 人数')]
endpoints = [(2019, 2020), (2019, 2025), (2020, 2025), (2019, 2024)]
for series, col, label in specs:
    for y0, y1 in endpoints:
        a = get_annual(series, y0, col)
        b = get_annual(series, y1, col)
        pb, plo, phi = poisson_band(a, b)
        xa = rng.poisson(a, N)
        xb = rng.poisson(b, N)
        pct = (xb / xa - 1.0) * 100.0
        mc_lo, mc_med, mc_hi = np.percentile(pct, [2.5, 50, 97.5])
        change_rows.append({
            'series': series, 'measure': col, 'label': label,
            'start_year': y0, 'end_year': y1,
            'count_start': a, 'count_end': b,
            'point_pct': pb, 'analytic_ci_low': plo, 'analytic_ci_high': phi,
            'mc_median_pct': round(float(mc_med), 2),
            'mc_ci_low': round(float(mc_lo), 2), 'mc_ci_high': round(float(mc_hi), 2),
            'mc_sd_pct': round(float(pct.std(ddof=1)), 2),
        })
change_df = pd.DataFrame(change_rows)
change_df.to_csv(OUT / 'uncertainty_percent_changes.csv', index=False, encoding='utf-8-sig')
# consistency check analytic vs MC for headline
for _, r in change_df.iterrows():
    if (r['series'], r['start_year'], r['end_year']) in [('sword',2019,2020),('sword',2019,2025),('sword',2020,2025),
                                                           ('epiderm',2019,2020),('epiderm',2019,2025),('epiderm',2020,2025)] and r['measure']=='diagnoses':
        check(f"mc_vs_analytic_{r['series']}_{r['start_year']}_{r['end_year']}",
              abs(r['mc_ci_low'] - r['analytic_ci_low']) <= 1.0 and abs(r['mc_ci_high'] - r['analytic_ci_high']) <= 1.0,
              f"MC {r['mc_ci_low']} to {r['mc_ci_high']} vs analytic {r['analytic_ci_low']} to {r['analytic_ci_high']}")

# ---------- 2. category contribution decomposition ----------
contrib_rows = []
for series in ['sword', 'epiderm']:
    d = catp[(catp.series == series) & (catp.level == 'top') & (catp.sex == 'Total') & (catp.year.isin([2019, 2025]))]
    pv = d.pivot(index='category', columns='year', values='count')
    c19 = pv[2019].to_numpy(dtype=float)
    c25 = pv[2025].to_numpy(dtype=float)
    total19, total25 = c19.sum(), c25.sum()
    check(f'cat_sum_{series}_2019', int(total19) == get_annual(series, 2019, 'diagnoses'), f'{total19}')
    check(f'cat_sum_{series}_2025', int(total25) == get_annual(series, 2025, 'diagnoses'), f'{total25}')
    delta = total19 - total25
    point = (c19 - c25) / delta * 100.0
    check(f'cat_contrib_sum_{series}', abs(point.sum() - 100.0) < 1e-6, f'{point.sum():.6f}')
    d19 = rng.poisson(c19.astype(int), size=(N, len(c19)))
    d25 = rng.poisson(c25.astype(int), size=(N, len(c25)))
    dtot = d19.sum(axis=1) - d25.sum(axis=1)
    valid = dtot > 0
    contrib = (d19[valid] - d25[valid]) / dtot[valid, None] * 100.0
    lo = np.percentile(contrib, 2.5, axis=0)
    md = np.percentile(contrib, 50, axis=0)
    hi = np.percentile(contrib, 97.5, axis=0)
    for i, cat in enumerate(pv.index):
        contrib_rows.append({
            'series': series, 'category': cat,
            'count_2019': int(c19[i]), 'count_2025': int(c25[i]),
            'change': int(c19[i] - c25[i]),
            'contribution_pct': round(float(point[i]), 2),
            'mc_median_pct': round(float(md[i]), 2),
            'mc_ci_low': round(float(lo[i]), 2),
            'mc_ci_high': round(float(hi[i]), 2),
        })
contrib_df = pd.DataFrame(contrib_rows).sort_values(['series', 'contribution_pct'], ascending=[True, False])
contrib_df.to_csv(OUT / 'uncertainty_category_contributions.csv', index=False, encoding='utf-8-sig')

# specific manuscript category point values
def cval(series, cat, field):
    return float(contrib_df[(contrib_df.series == series) & (contrib_df.category == cat)][field].iloc[0])
check('contrib_sword_nmpd', abs(cval('sword', 'Non-malignant pleural disease', 'contribution_pct') - 43.30) <= 0.01, '43.30')
check('contrib_sword_asthma', abs(cval('sword', 'Asthma', 'contribution_pct') - 19.35) <= 0.01, '19.35')
check('contrib_sword_meso', abs(cval('sword', 'Mesothelioma', 'contribution_pct') - 13.99) <= 0.01, '13.99')
check('contrib_sword_pneumo', abs(cval('sword', 'Pneumoconiosis (Total)', 'contribution_pct') - 11.31) <= 0.01, '11.31')
check('contrib_sword_lung', abs(cval('sword', 'Lung cancer', 'contribution_pct') - 10.86) <= 0.01, '10.86')
check('contrib_epiderm_cd', abs(cval('epiderm', 'Contact dermatitis', 'contribution_pct') - 82.98) <= 0.02, '82.98')
check('contrib_epiderm_neoplasia', abs(cval('epiderm', 'Neoplasia', 'contribution_pct') - 16.22) <= 0.01, '16.22')
check('contrib_epiderm_nail', abs(cval('epiderm', 'Nail', 'contribution_pct') - 1.74) <= 0.01, '1.74')

# ---------- 3. dual-count discrepancy (engineered-stone silicosis) ----------
s25 = silicosis[silicosis.year == 2025].iloc[0]
check('sil_total_2025', int(s25['silicosis_total']) == 49 and int(s25['engineered_stone']) == 20, '49 total, 20 engineered')
cum_es = int(silicosis['engineered_stone'].sum())
check('sil_cum_es', cum_es == 44, f'{cum_es}')
check('sil_share_2025', abs(round(20 / 49 * 100, 2) - 40.82) < 0.005, '40.82')
check('sil_share_report', abs(round(19 / 49 * 100, 2) - 38.78) < 0.005, '38.78')

def poisson_exact_ci(k):
    lo = 0.0 if k == 0 else stats.chi2.ppf(0.025, 2 * k) / 2.0
    hi = stats.chi2.ppf(0.975, 2 * (k + 1)) / 2.0
    return round(float(lo), 2), round(float(hi), 2)

def wilson_ci(k, n, z=Z):
    p = k / n
    den = 1 + z * z / n
    cen = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return round(max(0.0, cen - half) * 100, 2), round(min(1.0, cen + half) * 100, 2)

def cp_ci(k, n):
    lo = 0.0 if k == 0 else stats.beta.ppf(0.025, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(0.975, k + 1, n - k)
    return round(float(lo) * 100, 2), round(float(hi) * 100, 2)

dual = {
    'counts': {
        'table_2025': 20, 'report_2025': 19,
        'table_cumulative_1999_2025': 44, 'report_cumulative_1999_2025': 43,
        'silicosis_total_2025': 49,
        'table_share_pct': round(20 / 49 * 100, 2), 'report_share_pct': round(19 / 49 * 100, 2),
        'share_difference_pp': round((20 - 19) / 49 * 100, 2),
        'count_difference': 1, 'cumulative_difference': 1,
    },
    'poisson_exact_95ci': {
        '20': poisson_exact_ci(20), '19': poisson_exact_ci(19),
        '44': poisson_exact_ci(44), '43': poisson_exact_ci(43),
        '49': poisson_exact_ci(49),
    },
    'prob_count_within_1_of_20': round(float(stats.poisson.cdf(21, 20) - stats.poisson.cdf(18, 20)), 4),
    'prob_poisson20_le_19': round(float(stats.poisson.cdf(19, 20)), 4),
    'prob_poisson44_le_43': round(float(stats.poisson.cdf(43, 44)), 4),
    'share_ci': {
        '20_of_49_clopper_pearson_95ci': cp_ci(20, 49),
        '19_of_49_clopper_pearson_95ci': cp_ci(19, 49),
        '20_of_49_wilson_95ci': wilson_ci(20, 49),
        '19_of_49_wilson_95ci': wilson_ci(19, 49),
    },
}
# MC beta posterior for share difference (uniform prior)
p1 = rng.beta(20 + 1, 49 - 20 + 1, N)
p2 = rng.beta(19 + 1, 49 - 19 + 1, N)
diff_pp = (p1 - p2) * 100.0
dual['share_difference_mc'] = {
    'median_pp': round(float(np.median(diff_pp)), 2),
    'ci_low_pp': round(float(np.percentile(diff_pp, 2.5)), 2),
    'ci_high_pp': round(float(np.percentile(diff_pp, 97.5)), 2),
    'prob_difference_gt_0': round(float((diff_pp > 0).mean()), 4),
}
# growth under both counts
dual['growth_2024_to_2025'] = {
    'table_17_to_20_pct': round((20 / 17 - 1) * 100, 2),
    'report_17_to_19_pct': round((19 / 17 - 1) * 100, 2),
}
check('dual_table_growth', abs(dual['growth_2024_to_2025']['table_17_to_20_pct'] - 17.65) <= 0.01, '17.65')
check('dual_report_growth', abs(dual['growth_2024_to_2025']['report_17_to_19_pct'] - 11.76) <= 0.01, '11.76')

# ---------- 4. THORS06 2023-2025 22-case gap impact ----------
ty = three_year[(three_year.table == 'thors06') & (three_year.period == '2023-2025') & (three_year.sex == 'Total')]
rows = ty[ty.is_total_row == 0].copy()
total_sub = ty[ty.name.str.contains('Total number of causative substances', na=False)]
total_cases = ty[ty.name.str.contains('Total number of cases', na=False)]
sum_rows = int(rows['value'].sum())
printed = int(total_sub['value'].iloc[0])
cases = int(total_cases['value'].iloc[0])
gap = printed - sum_rows
check('thors06_rows_sum', sum_rows == 590, f'{sum_rows}')
check('thors06_printed', printed == 612, f'{printed}')
check('thors06_cases', cases == 268, f'{cases}')
check('thors06_gap', gap == 22, f'{gap}')
top = rows.sort_values('value', ascending=False).reset_index(drop=True)
top5 = top.head(5)
top5_sum = int(top5['value'].sum())
top3_sum = int(top5.head(3)['value'].sum())
check('thors06_top5_sum', top5_sum == 326, f'{top5_sum}')
check('thors06_top3_sum', top3_sum == 233, f'{top3_sum}')
check('thors06_top5_names', list(top5['name']) == ['Soaps and cleaners', 'Personal protective equipments(PPE)', 'Wet work', 'Rubber chemicals and materials', 'Resins and acrylics'], str(list(top5['name'])))
check('thors06_5th_rank', int(top5.iloc[4]['value']) == 34, f"{top5.iloc[4]['value']}")

# prior period 2020-2022 gap
ty_prev = three_year[(three_year.table == 'thors06') & (three_year.period == '2020-2022') & (three_year.sex == 'Total')]
prev_rows = ty_prev[ty_prev.is_total_row == 0]
prev_sum = int(prev_rows['value'].sum())
prev_printed = int(ty_prev[ty_prev.name.str.contains('Total number of causative substances', na=False)]['value'].iloc[0])
prev_cases = int(ty_prev[ty_prev.name.str.contains('Total number of cases', na=False)]['value'].iloc[0])
check('thors06_prev_sum', prev_sum == 610 and prev_printed == 612 and prev_cases == 281, f'{prev_sum},{prev_printed},{prev_cases}')

gap22 = {
    'rows_sum': sum_rows, 'printed_total': printed, 'gap': gap, 'cases': cases,
    'top5_names': list(top5['name']), 'top5_values': [int(x) for x in top5['value']],
    'top5_sum': top5_sum, 'top3_sum': top3_sum, 'fifth_rank_value': int(top5.iloc[4]['value']),
    'gap_pct_of_printed': round(gap / printed * 100, 2),
    'gap_pct_of_rows': round(gap / sum_rows * 100, 2),
    'scenarios': {
        'rows_complete_total_590': {
            'total': 590,
            'agents_per_case': round(590 / cases, 3),
            'top5_share_pct': round(326 / 590 * 100, 2),
            'top3_share_pct': round(233 / 590 * 100, 2),
        },
        'printed_total_612_missing_outside_top5': {
            'total': 612,
            'agents_per_case': round(612 / cases, 3),
            'top5_share_pct': round(326 / 612 * 100, 2),
            'top3_share_pct': round(233 / 612 * 100, 2),
        },
        'printed_total_612_missing_all_in_top5': {
            'total': 612,
            'agents_per_case': round(612 / cases, 3),
            'top5_share_pct': round(348 / 612 * 100, 2),
            'top3_share_pct': round(255 / 612 * 100, 2),
        },
    },
    'bounds': {
        'total_range': [590, 612],
        'agents_per_case_range': [round(590 / 268, 3), round(612 / 268, 3)],
        'top5_share_range_pct': [round(326 / 612 * 100, 2), round(348 / 612 * 100, 2)],
        'top3_share_range_pct': [round(233 / 612 * 100, 2), round(255 / 612 * 100, 2)],
        'max_single_missing_substance': 22,
        'top5_composition_unchanged': bool(22 < int(top5.iloc[4]['value'])),
        'top3_ranking_unchanged': bool(22 < int(top5.iloc[2]['value'])),
        'over_half_holds': bool(326 / 612 * 100 > 50),
        'prior_2020_2022': {
            'rows_sum': prev_sum, 'printed_total': prev_printed, 'cases': prev_cases,
            'agents_per_case_range': [round(prev_sum / prev_cases, 3), round(prev_printed / prev_cases, 3)],
        },
        'agents_per_case_increase_persists': bool(590 / 268 > prev_printed / prev_cases),
    },
}
check('gap_top5_unchanged', gap22['bounds']['top5_composition_unchanged'], '22 < 34')
check('gap_over_half', gap22['bounds']['over_half_holds'], '326/612=53.27% > 50%')
check('gap_agents_increase', gap22['bounds']['agents_per_case_increase_persists'], '590/268=2.201 > 612/281=2.178')

# ---------- 5. country-cell suppression interval bounds ----------
code_map = {
    'A': 'Asthma', 'B': 'Inhalation accidents', 'C': 'Hypersensitivity pneumonitis',
    'D': 'Bronchitis/emphysema (COPD)', 'E': 'Infectious disease', 'F': 'Non-malignant pleural disease',
    'G': 'Mesothelioma', 'H': 'Lung cancer', 'I': 'Pneumoconiosis (Total)', 'J': 'Other respiratory disease',
}
def national_rows(series):
    out = []
    cps = catp[(catp.series == series) & (catp.level == 'top')]
    for _, r in cps.iterrows():
        out.append({'code': {v: k for k, v in code_map.items()}[r['category']], 'sex': r['sex'], 'year': int(r['year']), 'val': float(r['count'])})
    an = annual[annual.series == series]
    for _, r in an.iterrows():
        out += [
            {'code': 'R', 'sex': 'Total', 'year': int(r['year']), 'val': float(r['diagnoses'])},
            {'code': 'R', 'sex': 'Female', 'year': int(r['year']), 'val': float(r['female_diagnoses'])},
            {'code': 'R', 'sex': 'Male', 'year': int(r['year']), 'val': float(r['male_diagnoses'])},
            {'code': 'T', 'sex': 'Total', 'year': int(r['year']), 'val': float(r['individuals'])},
            {'code': 'T', 'sex': 'Female', 'year': int(r['year']), 'val': float(r['female_individuals'])},
            {'code': 'T', 'sex': 'Male', 'year': int(r['year']), 'val': float(r['male_individuals'])},
        ]
    return pd.DataFrame(out)

nat = national_rows('sword')
cs = country[country.series == 'sword']
periods = ['1999-2001', '2002-2004', '2005-2007', '2008-2010', '2011-2013', '2014-2016', '2017-2019', '2020-2022', '2023-2025']
recs = []
for (sex, code, period), grp in cs.groupby(['sex', 'code', 'period']):
    y0 = int(period[:4])
    ys = [y0, y0 + 1, y0 + 2]
    nv = nat[(nat.code == code) & (nat.sex == sex) & (nat.year.isin(ys))]['val']
    assert len(nv) == 3, (sex, code, period, len(nv))
    national_avg = float(nv.mean())
    sumc = float(grp['value'].sum())
    dev = round(sumc - national_avg, 2)
    vals = {r['country']: float(r['value']) for _, r in grp.iterrows()}
    # suppressed candidates: printed zero or missing country row among England/Scotland/Wales
    k = sum(1 for c in ['England', 'Scotland', 'Wales'] if vals.get(c, 0) == 0)
    recs.append({
        'sex': sex, 'code': code, 'diagnosis': code_map.get(code, 'Total diagnoses' if code == 'R' else 'Total individuals'),
        'period': period, 'sum_countries': sumc, 'national_avg': round(national_avg, 2),
        'dev': dev, 'deficit': round(national_avg - sumc, 2),
        'k_suppressed_candidates': int(k),
        'vals': vals,
    })
cells = pd.DataFrame(recs)
check('country_n_cells', len(cells) == 324, f'{len(cells)}')
bad = cells[cells.dev < -1.5].copy().sort_values(['deficit'], ascending=False)
check('country_n_deficit', len(bad) == 18, f'{len(bad)}')
check('country_max_deficit', abs(bad['deficit'].max() - 16.67) < 0.01, f"{bad['deficit'].max()}")
check('country_no_excess', int((cells.dev > 1.5).sum()) == 0, '0')

bad['visible_country_cells'] = 3 - bad['k_suppressed_candidates']
bad['rounding_halfwidth'] = 0.5 * bad['visible_country_cells']
bad['suppressed_total_lower'] = (bad['deficit'] - bad['rounding_halfwidth']).clip(lower=0).round(2)
bad['suppressed_total_upper'] = (bad['deficit'] + bad['rounding_halfwidth']).round(2)
bad['rule_capacity_10k'] = (10 * bad['k_suppressed_candidates']).astype(float)
bad['interval_feasible'] = bad['suppressed_total_upper'] <= bad['rule_capacity_10k']
bad['single_cell_value_low'] = np.maximum(0.0, bad['suppressed_total_lower'] - 10.0 * (bad['k_suppressed_candidates'] - 1)).round(2)
bad['single_cell_value_high'] = np.minimum(10.0, bad['suppressed_total_upper']).round(2)
bad['hidden_share_lower_pct'] = (bad['suppressed_total_lower'] / bad['national_avg'] * 100).round(1)
bad['hidden_share_upper_pct'] = (bad['suppressed_total_upper'] / bad['national_avg'] * 100).round(1)
bad['country_values'] = bad['vals'].apply(lambda d: ', '.join(f'{k}={int(v)}' for k, v in d.items()))
check('country_intervals_feasible', bool(bad['interval_feasible'].all()), 'S_upper <= 10k for all 18 cells')
check('country_hidden_share_le_100', bool((bad['hidden_share_upper_pct'] <= 100.01).all()), 'concealed share <= 100%')

country_out = bad[['sex', 'code', 'diagnosis', 'period', 'sum_countries', 'national_avg', 'deficit',
                   'k_suppressed_candidates', 'visible_country_cells', 'suppressed_total_lower', 'suppressed_total_upper',
                   'rule_capacity_10k', 'single_cell_value_low', 'single_cell_value_high',
                   'hidden_share_lower_pct', 'hidden_share_upper_pct', 'country_values']].copy()
country_out.to_csv(OUT / 'uncertainty_country_suppression_18cells.csv', index=False, encoding='utf-8-sig')

agg = {
    'n_cells_total': int(len(cells)),
    'n_deficit_cells': int(len(bad)),
    'deficit_cells_detail': country_out.to_dict(orient='records'),
    'sum_deficit_18cells': round(float(bad['deficit'].sum()), 2),
    'sum_lower_18cells': round(float(bad['suppressed_total_lower'].sum()), 2),
    'sum_upper_18cells': round(float(bad['suppressed_total_upper'].sum()), 2),
    'sum_rule_capacity_18cells': round(float(bad['rule_capacity_10k'].sum()), 2),
    'sum_national_avg_18cells': round(float(bad['national_avg'].sum()), 2),
    'sum_national_avg_all324cells': round(float(cells['national_avg'].sum()), 2),
    'sum_sum_countries_all324': round(float(cells['sum_countries'].sum()), 2),
    'sum_deficit_all324': round(float((cells['national_avg'] - cells['sum_countries']).clip(lower=0).sum()), 2),
    'upper_share_of_all324_national_pct': round(float(bad['suppressed_total_upper'].sum()) / float(cells['national_avg'].sum()) * 100, 2),
    'lower_share_of_all324_national_pct': round(float(bad['suppressed_total_lower'].sum()) / float(cells['national_avg'].sum()) * 100, 2),
}
main_window_bad = country_out[country_out['period'].isin(['2020-2022', '2023-2025'])]
agg['main_window_2020_2025_cells'] = main_window_bad.to_dict(orient='records')

# ---------- write JSON ----------
result = {
    'task': 'PHR 定向升级第 2 项：不确定性量化与测量误差预算',
    'generated': '2026-12-29',
    'seed': SEED, 'mc_draws': N,
    'definitions': {
        'percent_change': '100*(N_end/N_start-1), N_y ~ Poisson(observed count)',
        'analytic_band': 'Poisson log-ratio approximation 95% band, as in v2.1 manuscript, used as check',
        'category_contribution': '100*(c_2019 - c_2025)/(T_2019 - T_2025), all category counts drawn independently Poisson and total recomputed as sum',
        'dual_count_ci': 'exact Poisson 95% CI via chi-square; proportions via Clopper-Pearson and Wilson; share difference via Beta(21,30) minus Beta(20,30) posterior draws, uniform prior',
        'thors06_gap': 'scenario bounds under rows-complete (590) versus printed-total (612) readings and all/missing allocation to top-5',
        'suppression_bounds': 'deficit D = national annual average minus sum of printed country cells; visible positive cells are rounded integers each +/-0.5, so concealed total S in [max(0,D-0.5*m), D+0.5*m] with m visible cells (m=3-k); feasible because S_upper <= 10*k (each of k suppressed zero or missing cells is <10); single suppressed cell range [max(0,S_low-10*(k-1)), min(10,S_high)]',
        'caution': 'descriptive parametric count-model bands, not official THOR uncertainty intervals or sampling confidence intervals',
    },
    'input_assertions': assertions,
    'n_assertions': len(assertions),
    'n_assertions_failed': sum(1 for a in assertions if not a['passed']),
    'percent_changes': change_rows,
    'category_contributions': contrib_rows,
    'dual_count': dual,
    'thors06_gap22': gap22,
    'country_suppression': agg,
}
with open(OUT / 'uncertainty_budget_result.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=1)

print('assertions', len(assertions), 'failed', sum(1 for a in assertions if not a['passed']))
print('\nMAIN CHANGES')
for r in change_rows:
    print(r['series'], r['measure'], r['start_year'], r['end_year'], r['point_pct'], (r['analytic_ci_low'], r['analytic_ci_high']), 'MC', (r['mc_ci_low'], r['mc_ci_high']))
print('\nCONTRIBUTIONS sword')
print(contrib_df[contrib_df.series == 'sword'][['category', 'count_2019', 'count_2025', 'contribution_pct', 'mc_ci_low', 'mc_ci_high']].to_string(index=False))
print('\nCONTRIBUTIONS epiderm')
print(contrib_df[contrib_df.series == 'epiderm'][['category', 'count_2019', 'count_2025', 'contribution_pct', 'mc_ci_low', 'mc_ci_high']].to_string(index=False))
print('\nDUAL'); print(json.dumps(dual, ensure_ascii=False, indent=1))
print('\nGAP22'); print(json.dumps(gap22, ensure_ascii=False, indent=1))
print('\nCOUNTRY AGG'); print(json.dumps({k: v for k, v in agg.items() if k not in ('deficit_cells_detail', 'main_window_2020_2025_cells')}, ensure_ascii=False, indent=1))
print('\n18 CELLS'); print(country_out.to_string(index=False))
