# 08 — Tasks to run in Google Antigravity (or any browser agent)

I can't run Google Antigravity from this cloud session; it's a desktop app on your machine. These are the gaps I couldn't close from here. Paste each prompt into Antigravity's agent (browser mode) and save the outputs into this folder (`data/`).

## Task 1 — HS-8 import data from tradestat (Ministry of Commerce)
```
Open https://tradestat.commerce.gov.in/ (Import > Commodity-wise, 8-digit, all countries).
For financial years 2022-23, 2023-24, 2024-25, 2025-26 get India's import value (US$ million) and quantity
for every 8-digit code under: 8504 90, 8503 00, 8504 50, 7225 11, 8480 71, 8480 79.
Then for the same codes get the country-wise split for 2025-26.
Save as CSV: hs8, description, year, value_usd_mn, qty, unit, top_country, top_country_share.
Report the 8-digit lines that are clearly laminations / cores / stator-rotor parts / moulds.
```

## Task 2 — State incentive comparison
```
For Gujarat, Maharashtra, Telangana and Tamil Nadu, find the current industrial policy for MSME manufacturing.
For a ₹10 crore electrical-steel lamination unit, extract: capital subsidy %, cap, interest subvention,
SGST reimbursement, power-tariff concession, stamp duty waiver, land rate in nearest industrial estate,
policy validity date, application portal URL. Use only official .gov.in policy PDFs. Output a table with links.
```

## Task 3 — Trade-remedy status
```
On https://www.dgtr.gov.in/ find the current status (initiation, preliminary, final findings, Ministry of Finance
customs notification) of anti-dumping cases on (a) CRGO electrical steel and amorphous metal from China, Japan,
Korea, Russia (initiated 22 June 2026) and (b) confirm the CRNO duty on China in force since 18 Dec 2025
(Notification 35/2025-Cus(ADD)) on the e-Gazette, with rates per exporter.
Also check whether any case covers finished laminations, cores or motor parts. Give dates and notification numbers.
```

## Task 4 — Competitor and buyer map
```
List Indian companies that (a) slit/cut CRGO or make transformer cores, (b) stamp CRNO motor laminations.
Include city, product, approximate capacity if stated, and customers if stated. Sources: company sites, IEEMA
member list, IndiaMART, DRHPs. Then list 30 likely buyers: distribution-transformer makers and BLDC fan/motor makers,
with contact pages. Mark every item with its source URL.
```

## Task 5 — Machine quotations (desk research)
```
Find suppliers (India, Europe, China, Japan) of: CRGO slitting lines, step-lap core cutting lines,
high-speed lamination presses (200–400 tonne), progressive dies for stator/rotor laminations, annealing furnaces.
Collect published price ranges or request-a-quote links, lead time, and Indian service presence.
```

## Task 6 — Scheme guidelines check
```
From msme.gov.in, cgtmse.in, kviconline.gov.in and meity.gov.in collect the current official guidelines for:
CGTMSE (limit, fee), PMEGP (project cap, subsidy %), CLCS-TU (status, %), MSE Procurement Policy (preference %,
annual target %), ECMS (smallest eligible category and minimum investment). Quote the clause and the PDF URL.
```

After running these, bring the outputs back to this repo. I'll update files 03 and 07 and build the project report.
