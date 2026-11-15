# Make-Up Air Heating Calculator (Ontario)

Sizes the heater in a make-up air unit: from the outdoor air volume and the winter design temperature it returns the required heater output in BTU/h, the gas input at a chosen efficiency, and the electric equivalent in kW.

**Live web tool:** https://dust2engineering.github.io/ontario-makeup-air-heating-calculator/web/

## How it works

- Output (BTU/h) = 1.08 x CFM x deltaT in degrees F (standard air).
- Gas input = output / efficiency. Electric kW = BTU/h / 3,412.

## Data in this repository

- makeup-air-data.json — the formula and SB-1 winter design temperatures for GTA-area municipalities, machine-readable.

## Command line

```bash
python3 makeup_air_heating.py --cfm 3000 --outdoor-c -19 --supply-c 18
```

## Worked examples

- [restaurant-mua-3000-cfm.md](examples/restaurant-mua-3000-cfm.md)
- [cafe-mua-1200-cfm.md](examples/cafe-mua-1200-cfm.md)

## Scope and limits

Preliminary design aid only. It does not replace the current Ontario Building Code or the judgement of the designer of record. Verify all values against the Code in force for your project before submitting drawings for permit.

## About

Maintained by **Dust 2 Engineering Inc.** (Mississauga, Ontario) — building permit drawings
(architectural, HVAC, plumbing, sprinkler, electrical) for restaurants and small commercial
projects across the Greater Toronto Area, stamped by an Ontario P.Eng. Flat rate $3,500–$5,000.

Category: HVAC / mechanical. More free Ontario code tools: see the full index at
https://github.com/dust2engineering
