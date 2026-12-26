#!/usr/bin/env python3
"""Galaxy Airlines flight 203 (Reno, 21 Jan 1985): speed from the propeller marks in the ground.
Inputs are printed in NTSB report AAR-86/01. Python 3, no packages. License: MIT."""
RPM, BLADES = 1020, 4                  # appendix E, item 2; four-blade propellers (item 3: a quarter turn per mark)
ELEV_FT = 4400                         # airport elevation, section 1.10
ALT_IN, TEMP_F = 30.07, 27             # observation at 0125 local, section 1.7
P_IN = 25.58                           # ambient pressure used in appendix E, page 2
KT = 1852 / 0.3048 / 3600              # feet per second in one knot

def ground_kt(gap_in):
    return gap_in / 12 * RPM / 60 * BLADES / KT

def pressure_in(alt_in=ALT_IN, elev=ELEV_FT):   # station pressure from the altimeter setting, standard atmosphere
    return ((alt_in ** 0.190284) - 1.313e-5 * elev) ** (1 / 0.190284)

def indicated_kt(true_kt, p_in, temp_f=TEMP_F):  # at ~100 kt compressibility is negligible: scale by sqrt(density ratio)
    sigma = (p_in / 29.92126) / (((temp_f - 32) / 1.8 + 273.15) / 288.15)
    return true_kt * sigma ** 0.5

if __name__ == "__main__":
    print(f"blade strikes per second: {RPM / 60 * BLADES:.0f}")
    print(f"station pressure: {pressure_in():.2f} inHg from the altimeter setting, {P_IN} in appendix E")
    print("gap, in | ground speed, kt | indicated, kt (our conversion, calm wind)")
    for g in (31, 31.5, 32):
        v = ground_kt(g); print(f"{g:7} | {v:16.1f} | {indicated_kt(v, pressure_in()):.1f} (with {P_IN} inHg: {indicated_kt(v, P_IN):.1f})")
    v = ground_kt(31.5)
    for w in (-4, 4):
        print(f"if the wind had a {abs(w)} kt {'tailwind' if w < 0 else 'headwind'} part: {indicated_kt(v + w, pressure_in()):.1f}")
