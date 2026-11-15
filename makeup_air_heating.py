#!/usr/bin/env python3
"""Make-up air heating load: how much heat to temper incoming outdoor air."""
import argparse

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cfm", type=float, required=True)
    p.add_argument("--outdoor-c", type=float, default=-19)
    p.add_argument("--supply-c", type=float, default=18)
    p.add_argument("--efficiency", type=float, default=0.80)
    a = p.parse_args()
    dt_f = (a.supply_c - a.outdoor_c) * 9 / 5
    out_btu = 1.08 * a.cfm * dt_f
    print(f"Outdoor air {a.cfm:g} CFM, from {a.outdoor_c:g} C to {a.supply_c:g} C (deltaT {dt_f:.0f} F)")
    print(f"Heater output required: {out_btu:,.0f} BTU/h ({out_btu / 3412:.1f} kW)")
    print(f"Gas input at {a.efficiency:.0%} efficiency: {out_btu / a.efficiency:,.0f} BTU/h")
    print(f"If electric: {out_btu / 3412:.1f} kW of element capacity")

if __name__ == "__main__":
    main()
