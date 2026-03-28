#!/usr/bin/env python3
"""temp_conv - Temperature converter between Celsius, Fahrenheit, Kelvin."""
import sys
def convert(val, fr, to):
    fr, to = fr.upper(), to.upper()
    if fr == to: return val
    if fr == "C": return val*9/5+32 if to == "F" else val+273.15
    if fr == "F": c = (val-32)*5/9; return c if to == "C" else c+273.15
    if fr == "K": c = val-273.15; return c if to == "C" else c*9/5+32
    raise ValueError(f"Unknown: {fr}")
if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: temp_conv <value> <from> <to>"); sys.exit(1)
    r = convert(float(sys.argv[1]), sys.argv[2], sys.argv[3])
    print(f"{sys.argv[1]}°{sys.argv[2].upper()} = {r:.2f}°{sys.argv[3].upper()}")
