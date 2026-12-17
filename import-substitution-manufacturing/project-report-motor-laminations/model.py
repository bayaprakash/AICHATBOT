"""Motor-lamination plant - financial model.

EVERY INPUT IS AN ASSUMPTION. Replace with machine quotes, steel quotes and buyer prices.
Run:  python3 model.py   (prints the markdown tables used in the project report)

Two plans:
  Phase 1  - lean JOB-WORK unit: customer supplies CRNO steel, we charge a conversion rate per kg.
  Phase 2  - full OWN-MATERIAL plant: we buy steel and sell laminations / stacked cores.
Working capital in Phase 2 is funded 25% by promoter margin and 75% by a bank cash-credit (CC) limit,
which is how Indian banks normally fund it.
"""

def irr(flows):
    lo, hi = -0.99, 3.0
    for _ in range(300):
        mid = (lo + hi) / 2
        npv = sum(c / (1 + mid) ** i for i, c in enumerate(flows))
        lo, hi = (mid, hi) if npv > 0 else (lo, mid)
    return mid


# ---------------- Phase 1: job-work ----------------
P1 = dict(
    capex_cr=2.5, plant_cr=2.2,
    capacity_t=1500,                 # 4 conventional power presses (Indian, some used) + 1 Indian HS press; leased shed
    util=[0.35, 0.60, 0.75, 0.80, 0.80, 0.80, 0.80],
    conv_rate_kg=22.0,               # job-work conversion charge Rs/kg (ASSUMPTION - no public rate found)
    var_cost_kg=7.0,                 # power, die upkeep, consumables, handling
    staff_cr=[0.40, 0.48, 0.55, 0.58, 0.61, 0.64, 0.67],
    admin_cr=[0.15, 0.17, 0.19, 0.2, 0.21, 0.22, 0.23],
    debt_share=0.70, rate=0.10, tenor=6, moratorium=1, tax=0.25, dep=0.15,
    debtor_days=60,
)


def run_p1(p):
    debt = p['capex_cr'] * p['debt_share']; equity = p['capex_cr'] - debt
    bal = debt; wdv = p['plant_cr']; prev_wc = 0; rows = []
    for y in range(7):
        kg = p['capacity_t'] * p['util'][y] * 1000
        rev = kg * p['conv_rate_kg'] / 1e7
        ebitda = rev - kg * p['var_cost_kg'] / 1e7 - p['staff_cr'][y] - p['admin_cr'][y]
        dep = wdv * p['dep']; wdv -= dep
        interest = bal * p['rate']
        repay = 0 if y < p['moratorium'] else min(bal, debt / (p['tenor'] - p['moratorium']))
        pbt = ebitda - dep - interest; tax = max(0, pbt) * p['tax']; pat = pbt - tax
        wc = rev * p['debtor_days'] / 365; dwc = wc - prev_wc; prev_wc = wc
        cfads = ebitda - tax - dwc
        rows.append(dict(year=y + 1, t=kg / 1000, rev=rev, ebitda=ebitda, pat=pat, wc=wc,
                         dscr=cfads / (interest + repay) if interest + repay else float('nan'),
                         fcf=cfads - interest - repay))
        bal -= repay
    flows = [-equity] + [r['fcf'] for r in rows]; flows[-1] += 5 * rows[-1]['ebitda'] - bal
    return rows, equity, debt, flows


# ---------------- Phase 2: own material ----------------
P2 = dict(
    capex_cr=15.8, plant_cr=11.4, bldg_cr=3.0,
    capacity_t=3600,                 # 2 high-speed + 2 conventional presses, annealing, stacking
    util=[0.30, 0.55, 0.70, 0.75, 0.80, 0.80, 0.80],
    crno_kg=85.0,                    # CRNO coil delivered Rs/kg (ASSUMPTION)
    yield_=0.75,                     # finished kg per kg steel; stator + rotor nested
    scrap_kg=32.0,                   # scrap realisation Rs/kg (ASSUMPTION)
    spread_kg=22.4,                  # price over net steel cost; 125 Rs/kg at base steel price
    pass_through=True,               # price indexed to steel (standard OEM practice - must be in contract)
    va_share=[0.0, 0.10, 0.25, 0.35, 0.40, 0.40, 0.40],   # stacked/welded cores, BLDC/EV precision
    va_premium_kg=35.0, va_extra_cost_kg=8.0,
    var_cost_kg=7.0,
    staff_cr=[1.2, 1.5, 1.7, 1.8, 1.9, 2.0, 2.1],
    admin_cr=[0.4, 0.45, 0.5, 0.55, 0.6, 0.6, 0.65],
    debt_share=0.70, rate=0.10, cc_rate=0.105, tenor=7, moratorium=1, tax=0.25,
    dep_plant=0.15, dep_bldg=0.05, subsidy_pct=0.0,
    debtor_days=60, inventory_days=45, creditor_days=15, base_crno=85.0,
)


def run_p2(p):
    debt = p['capex_cr'] * p['debt_share']; equity = p['capex_cr'] - debt
    bal = debt; wp = p['plant_cr']; wb = p['bldg_cr']; prev_wc = 0; rows = []; margin_total = 0
    for y in range(7):
        kg = p['capacity_t'] * p['util'][y] * 1000
        net_steel_kg = p['crno_kg'] / p['yield_'] - (1 - p['yield_']) / p['yield_'] * p['scrap_kg']
        cy = 0.75   # contract yield used in the buyer's price formula; actual yield losses are ours
        indexed = p['crno_kg'] / cy - (1 - cy) / cy * p['scrap_kg']
        base_net = p['base_crno'] / cy - (1 - cy) / cy * p['scrap_kg']
        price = (indexed if p['pass_through'] else base_net) + p['spread_kg'] + p['va_share'][y] * p['va_premium_kg']
        rev = kg * price / 1e7
        steel_gross = kg / p['yield_'] * p['crno_kg'] / 1e7
        ebitda = (kg * (price - net_steel_kg - p['var_cost_kg'] - p['va_share'][y] * p['va_extra_cost_kg']) / 1e7
                  - p['staff_cr'][y] - p['admin_cr'][y])
        dep = wp * p['dep_plant'] + wb * p['dep_bldg']; wp *= 1 - p['dep_plant']; wb *= 1 - p['dep_bldg']
        wc = (rev * p['debtor_days'] + steel_gross * (p['inventory_days'] - p['creditor_days'])) / 365
        dwc = wc - prev_wc; prev_wc = wc
        promoter_margin = 0.25 * dwc; cc = 0.75 * wc; margin_total += promoter_margin
        interest = bal * p['rate'] + cc * p['cc_rate']
        repay = 0 if y < p['moratorium'] else min(bal, debt / (p['tenor'] - p['moratorium']))
        pbt = ebitda - dep - interest; tax = max(0, pbt) * p['tax']; pat = pbt - tax
        cfads = ebitda - tax - promoter_margin - cc * p['cc_rate']
        sub = p['plant_cr'] * p['subsidy_pct'] if y == 1 else 0
        rows.append(dict(year=y + 1, t=kg / 1000, price=price, rev=rev, ebitda=ebitda, pat=pat, wc=wc, cc=cc,
                         dscr=cfads / (bal * p['rate'] + repay) if bal * p['rate'] + repay else float('nan'),
                         fcf=cfads - bal * p['rate'] - repay + sub))
        bal -= repay
    flows = [-equity] + [r['fcf'] for r in rows]
    flows[-1] += 5 * rows[-1]['ebitda'] - bal + 0.75 * 0  # CC rolls over; promoter margin stays invested
    return rows, equity, debt, flows


def table(rows, extra_price=False):
    h = '| Year | Tonnes | ' + ('Avg price ₹/kg | ' if extra_price else '') + \
        'Revenue ₹ cr | EBITDA ₹ cr | EBITDA % | PAT ₹ cr | Working capital ₹ cr | DSCR (term loan) |'
    print(h); print('|' + '---|' * (h.count('|') - 1))
    for r in rows:
        pr = f"{r['price']:.0f} | " if extra_price else ''
        print(f"| {r['year']} | {r['t']:,.0f} | {pr}{r['rev']:.1f} | {r['ebitda']:.2f} | "
              f"{100 * r['ebitda'] / r['rev']:.1f}% | {r['pat']:.2f} | {r['wc']:.1f} | {r['dscr']:.2f} |")


if __name__ == '__main__':
    print('## Phase 1 — job-work unit\n')
    rows, eq, debt, fl = run_p1(P1)
    print(f'Project cost ₹{P1["capex_cr"]} cr = equity ₹{eq:.2f} cr + term loan ₹{debt:.2f} cr\n')
    table(rows)
    d = [r['dscr'] for r in rows[1:] if r['dscr'] == r['dscr']]
    print(f'\nAverage DSCR yrs 2–7: {sum(d)/len(d):.2f} · minimum {min(d):.2f} · equity IRR {irr(fl)*100:.0f}%\n')
    print('| Phase 1 sensitivity | Yr-4 EBITDA ₹ cr | Min DSCR | Equity IRR |\n|---|---|---|---|')
    for n, ch in [('Base', {}), ('Conversion rate ₹18/kg', {'conv_rate_kg': 18}),
                  ('Conversion rate ₹26/kg', {'conv_rate_kg': 26}),
                  ('Utilisation 20 pts lower', {'util': [0.35] + [u - 0.2 for u in P1['util'][1:]]})]:
        p = dict(P1); p.update(ch); rr, _, _, ff = run_p1(p)
        print(f"| {n} | {rr[3]['ebitda']:.2f} | {min(r['dscr'] for r in rr[1:] if r['dscr'] == r['dscr']):.2f} | {irr(ff)*100:.0f}% |")

    print('\n## Phase 2 — own-material plant\n')
    rows, eq, debt, fl = run_p2(P2)
    print(f'Project cost ₹{P2["capex_cr"]} cr = equity ₹{eq:.2f} cr + term loan ₹{debt:.2f} cr; '
          f'working capital funded 75% by bank CC limit\n')
    table(rows, True)
    d = [r['dscr'] for r in rows[1:] if r['dscr'] == r['dscr']]
    print(f'\nAverage DSCR yrs 2–7: {sum(d)/len(d):.2f} · minimum {min(d):.2f} · equity IRR {irr(fl)*100:.0f}%\n')
    print('| Phase 2 sensitivity | Yr-4 EBITDA ₹ cr | Yr-4 EBITDA % | Min DSCR | Equity IRR |\n|---|---|---|---|---|')
    for n, ch in [('Base (steel price passed through)', {}),
                  ('Steel +₹10/kg, passed through', {'crno_kg': 95}),
                  ('Steel +₹10/kg, NOT passed through', {'crno_kg': 95, 'pass_through': False}),
                  ('Spread −₹5/kg (price pressure)', {'spread_kg': 17.4}),
                  ('Actual yield 70% vs 75% in price formula', {'yield_': 0.70}),
                  ('Utilisation 20 pts lower', {'util': [0.30] + [u - 0.2 for u in P2['util'][1:]]}),
                  ('No value-added mix', {'va_share': [0] * 7}),
                  ('25% state capital subsidy on plant', {'subsidy_pct': 0.25}),
                  ('RECOMMENDED: built after Phase 1 (anchor buyers, util 50/70/80%), 2-yr moratorium',
                   {'util': [0.50, 0.70, 0.80, 0.80, 0.80, 0.80, 0.80], 'moratorium': 2, 'tenor': 8,
                    'va_share': [0.15, 0.30, 0.40, 0.40, 0.40, 0.40, 0.40]})]:
        p = dict(P2); p.update(ch); rr, _, _, ff = run_p2(p)
        print(f"| {n} | {rr[3]['ebitda']:.2f} | {100*rr[3]['ebitda']/rr[3]['rev']:.1f}% | "
              f"{min(r['dscr'] for r in rr[1:] if r['dscr'] == r['dscr']):.2f} | {irr(ff)*100:.0f}% |")
