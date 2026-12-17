# 06 — Product-level import data (UN Comtrade, calendar year 2025)

> **Source:** UN Comtrade public API, India as reporter, imports, HS 6-digit, calendar years 2022 and 2025, total and from China. Values are US$ CIF as reported by India. Pulled 17 Dec 2026. Full table: [data/india_imports_hs6_over50m_2025.csv](data/india_imports_hs6_over50m_2025.csv) (1,187 products above $50M). Scripts to rerun it are in `data/`.
>
> **Limits:** HS-6 codes are broad (e.g. 850300 covers *all* motor/generator parts, from fan laminations to wind-turbine parts). India's own 8-digit codes (tradestat.commerce.gov.in) split these further — that site was not reachable from here (see file 08). Calendar 2025 is not the same as FY26.

## Latest data check (17 Dec 2026): Jan–Aug 2026 vs Jan–Aug 2025
Annual 2026 data does not exist yet. Comtrade has India's **monthly data up to August 2026**; September onwards is not published. Comparing the same eight months:

| HS-6 | Product | Jan–Aug 2026 | Jan–Aug 2025 | Change |
|---|---|---|---|---|
| 850300 | Motor/generator parts | $1,233M | $600M | **+105%** |
| 850490 | Transformer/converter/inductor parts | $754M | $577M | **+31%** |
| 850450 | Inductors | $454M | $369M | +23% |
| 853590 | Switching/protection apparatus (>1 kV) | $189M | $152M | +24% |
| 848071 | Injection/compression moulds | $339M | $309M | +10% |
| 848079 | Other moulds | $219M | $214M | +2% |
| 722511 | CRGO electrical steel | $411M | $516M | **−20%** |
| 860719 | Railway axles/wheels/parts | $157M | $205M | −23% |

**What this says:**
- The import gap in the top pick is **widening fast in 2026**. Motor-parts imports in eight months already exceed all of 2025.
- 850300 also includes generator parts, e.g. for wind turbines, so part of the jump may not be laminations. The 8-digit split (file 08, Task 1) is needed to confirm.
- CRGO imports fell. Possible reasons are buyers waiting on the anti-dumping probe, price falls or more domestic supply. Not verified.
- Moulds are flat. Railway parts fell.

## Headline checks
- India's CY2025 imports in this data: **$752.7B** — consistent with the ~$775B FY26 figure in file 01.
- **1,187 HS-6 products had imports above $50M** in 2025 (total $716.5B). This is close to the government's reported list of 1,272 products above $50M (file 01), so it is a reasonable stand-in for that unpublished list.
- After removing oil, gold/gems, food, fertilizer, ores, base metals, aircraft/ships and other non-startable chapters: **888 products, $275B** — the realistic manufacturing pool.

## Ranked: products where China dominates and imports are growing
(Value = 2025 imports; China % = China's share; CAGR = 2022→2025 growth per year.)

| HS-6 | Product | 2025 imports | China % | CAGR | Founder-startable? |
|---|---|---|---|---|---|
| 850300 | **Parts of electric motors/generators** (laminations, stators, rotors, housings) | $1,197M | 82% | +16.9% | **Yes — lamination/stamping layer** |
| 850490 | **Parts of transformers, converters, inductors** (cores, laminations, fittings) | $891M | 75% | +18.8% | **Yes — core/lamination layer** |
| 848071 + 848079 | **Moulds for plastics/rubber** | $810M | 45% / 76% (Korea 39% of 848071) | +11–15% | **Yes — tool room** |
| 853400 | Printed circuit boards | $1,604M | 72% | +13.7% | Needs ECMS-scale capital |
| 850440 | Static converters (power supplies, inverters, chargers) | $2,175M | 63% | +11.1% | Yes for niche industrial units |
| 850450 | Inductors | $560M | 62% | +13.9% | Yes (magnetics winding) |
| 853690 / 853649 / 853590 | Switching apparatus, relays, protection devices | $1,427M / $331M / $261M | 40% / 55% / 64% | +17% / +23% / **+57%** | Partly — certification-heavy |
| 860719 | Railway axles/wheels/bogie parts | $325M | 91% | **+54%** | Capital-heavy (forging) |
| 848210 | Ball bearings | $593M | 58% | +5.9% | Hard (precision, brand trust) |
| 853224 | Multilayer ceramic capacitors (MLCC) | $412M | 48% | **+41.9%** | ECMS-scale, deep tech |
| 850511 | Permanent magnets | $216M | 82% | +7.5% | Magnet scheme winners only |
| 680422 | Grinding wheels | $233M | 65% | flat | Yes, but low growth |
| 732690 / 730890 | Misc. steel articles / steel structures | $1,156M / $407M | 49% / 73% | +15–17% | Yes, but too broad to target |
| 850760 | Li-ion cells/batteries | $4,084M | 93% | +16.8% | Gigafactory scale only |

## Correction to file 02 — medical consumables
The data **does not** support my earlier Tier-A placement of medical consumables as a China-substitution play:

| HS-6 | Product | 2025 imports | China % |
|---|---|---|---|
| 901831 | Syringes | $167M | **3%** |
| 901839 | Catheters, cannulae | $392M | **8%** |
| 382219 | Diagnostic reagents | $709M (+27%/yr) | 12% |
| 300215 | Immunological products | $731M (+29%/yr) | 2% |
| 902139 | Implants/artificial body parts | $269M | 2% |

These imports come mostly from the US, Europe and Japan — premium, regulated products. The gap is **quality and regulatory approval**, not price. It is still an opportunity, but it needs medical-grade technology and certification, so I'm moving it to Tier B.

## Tooling detail (supports the tool-room option)
| HS-6 | Product | 2025 imports | China % |
|---|---|---|---|
| 848071 | Injection/compression moulds | $482M | 45% (Korea 39%) |
| 848079 | Other moulds (blow, extrusion) | $328M | 76% |
| 846693 | Machine-tool parts and accessories | $328M | 31% |
| 820730 | Press/stamping tools | $262M | 29% |
| 820790 | Other interchangeable tools | $133M | 33% |

## Electrical-steel input (the key raw material for the top pick)
| HS-6 | Product | 2025 imports | Top sources |
|---|---|---|---|
| 722511 | Grain-oriented electrical steel (CRGO), wide | $706M | Japan 32%, China 32%, Russia 22%, Korea 8% |

Source-country splits from the same API: 850490 — China 75%, Germany 6%, Japan 2%; 850300 — China 82%, Romania 4%, Japan 3%; 860719 — China 91%; 853590 — China 64%, Germany 7%, Sweden 7%.
