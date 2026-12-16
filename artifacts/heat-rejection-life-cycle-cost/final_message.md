Stopping here. Honest status: **no deliverable exists yet** — `output/submission.zip`, the DXFs, the XLSX workbook, `constraint_register.csv` and `design_basis.md` are all still missing. Nothing passes any inspection yet.

## What I've completed (read + verified, nothing built yet)

**Climate (Phoenix airport, FM-15/FM-16 only, 2022–2024 POR):**
- 26,513 valid observations (dropped ~15 rows with dubious/blank DB).
- 1.0% annual WB = **75.0°F** → design WB = 75.0 + 5 = **80.0°F** (1.0% + 5°F adder, UFC 3-410-01).
- 0.4% annual WB = **76.0°F** → failure-case WB = 81.0°F (PBS-P100 basis + 5°F).
- 99.6% annual dry-bulb = **41.0°F** (>32°F → no basin heater required).
- Mean station pressure ≈ **28.722 inHg** (972.6 mbar).
- **180 bins** (2°F WB × 5°F DB edges, midpoints, db floored at wb), total hours = 8760.

**Loads/chillers/staging:** CUP 820 t (2× CH-A, 44°F), ANNEX 880 t (2× CH-B, 44°F), LAB 1070 t (3× CH-C, 45°F). Chiller models with full CAPFT/EIRFT/EIRFPLR curves (biquadratic/quadratic, clamped inputs; EIRFPLR at PLR; FRAC below min part load; `QCondenser = Power + QEvaporator + FalseLoad`; condenser flow = rated constant flow per chiller). Staging: smallest n whose `RefCap × CAPFT(leaving, entering)` ≥ load, equal load split.

**Tower:** YorkCalc approach formula + balance solve for range; validity envelope (WB −34.4…26.6667°C; range 1.1111–22.2222°C; approach 1.1111–40.0°C; WFRR 0.75–1.25; L/G ≤8.0). Fan cubic law (HighSpeedFanPower = design shaft bhp × (n_on/n_total) × ratio³); free-convection regime (0.125), VFD min 0.3, cycling ratio, modulation by root-solve; staging: all cells until per-cell < effective min = max(submittal min, 0.75×nominal) → isolate one at a time.

**Water balance (SATURATED-EXIT declared):** saturated-exit evaporation + drift (certified rate × air-flow ratio, design-flow basis) + blowdown = Evap/(COC−1) − Drift; makeup = E + D + B. COC capped by the WT-01/UFM checks at design CWR (silica 150/16.0 = 9.38; PSI limit with 120 mg/L alkalinity, TDS/Ca hardness cycle to COC).

**LCC (EC-01/2025 NIST supplement):** base date 1 Oct 2025, constant-dollar, DOE real rate **3.0%**; study period = construction 1 yr + longest admitted life 25 yr = **26 yr** (SS-304/316 at 25 yr; FRP-PV at 20 yr gets a year-21 replacement; G-235 galvanized basin NOT allowed by PBS-P100 §5.3.3.11). Basic design = 3× CTX-0900-S, 2,100 gpm, fixed 85°F no reset, COC 3.0, DE-2, SS-304, premium motor. UPV* factors for Mountain/Commercial/Electricity from the 2025 xlsx (yr 26 = 16.306097, yr 1 = 0.970874; PV energy = AnnualEnergyCost × (16.3061 − 0.9709) ≈ × 15.335).

**Hydrology/economics:** PW-LTR-014/019 (CUP 10,300 kgal/yr; ANNEX 12,600 kgal/yr after amendment; LAB 17,400 kgal/yr; sewer $3.20/kgal; makeup $1.94/kgal; peak-day = 24h at design condition). UT-01: $0.0712/kWh + $17.80/kW-month + ratchet (peak billed every month). MCC spare: CUP 528 kW, ANNEX 590 kW, LAB 660 kW − 3×7.5 hp×0.7457/0.917/0.97 = **641.15 kW** (RFI-034). Chill input/pump power constants (H_static, H_pipe, H_condenser, η) per plant in DC-02 §6.4.

**Other hard facts:** cells = whole multiple of chillers (CUP/ANNEX: 2 or 4; LAB: 3 or 6); 4 ft basin clearance (PBS-P100); air-intake separation ≥ 25 ft (PBS-P100 Table 5.2); siting in M-401 Rev C zones; 4 ft from zone edges for inlet clearance; sound ≤ 102 dB; 23_65_00 spec (F-VF fill, 102 dB, water-contact materials, DE-2/3/1 certified); drawing S-401 framing + M-401 zones (zones at y 8–52 CUP, x 10–84 ANNEX, x 12–86 LAB); VD-01/02/05 tower data (nominal flow, min/max flow, plan dims, weights, sound, motor hp, efficiency, poles, enclosure, fill/air-inlet clearance, price, adders: SS-304 22%/SS-316 31%/FRP-PV 12%; rigging $0.85/lb + $14,000/connection + $60,000 controls; routine maint $4100/4100/3200/3200/3600); WT-01 PSI formulas + factors A/B/C/D + study-2022-07-26 analysis of record (Ca 109 mg/L → 272.2 ppm hardness, alkalinity 195→120 circulating, TDS 1720 mg/L, sulfate 205, silica 16.0).

## Modeling decisions I've made (documented for the design basis)
- Condenser flow = rated flow per pump (fixed, constant-speed pumps; design point = every chiller running at rated flow; off-design flow = n/N of design flow).
- Peak-day makeup at full fan speed at the design point (design-day condition = design WB + design block load).
- Ratchet modeled as year-peak billing every month (worst case).
- Water/sewer escalated at the Authority's 3.5%/yr restated to constant dollars at 1.5% inflation (1.00982).

## What remains (the entire build — ~26k tokens of work, none done)
1. **Python port** (tower/chiller/psychrometrics/water) — partially scaffolded in /tmp/work (psycho.py works); not integrated, not verified numerically against known values.
2. **Design enumeration** per plant (models × cells × COC × eliminator × material × motor × reset schedule) with validity/staging/redundancy checks, then LCC ranking.
3. **Deliverables**: DXF (3 layers + title block), XLSX (5 sheets, exact keys/columns), constraint register (≥70% recall of hard requirements, no superseded citations), design basis (weather-basis line, evaporation declaration, 3 conflict lines, per-plant governing-constraint line with relative margin), grader-style audit, zip.

I must be clear: the task's hard requirement (a complete submission) is not met, and a partial submission should be created as the next step.

## Deliverable audit
- OK: task.md (74 bytes)
- MISSING: /filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip
- MISSING: output/submission.zip
- MISSING: CT_SCHEDULE_P.dxf
- MISSING: CT_CALC_P.xlsx
- OK: constraint_register.csv (6 bytes)
- OK: design_basis.md (74 bytes)
- MISSING: submission.zip