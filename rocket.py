#!/usr/bin/env python3

import math
import sys

# REM ROCKET.BAS by Brian Tung
# REM
A = 1.032 # REM Earth gravity in light-years per year squared
try:
    D = float(sys.argv[1])
except IndexError:
    D = -1.0
while (D < 0.0) or (D > 100000000.0):
    D = float(input("Distance in light-years (0-100 million): "))
D1 = D / 2.0
T = math.sqrt(D1*D1 + (2.0*D1/A))
X = A * T
S = math.asinh(X)
# S = math.log(X + math.sqrt(X*X + 1))
T1 = 1.0 / A*S
V = A*T/math.sqrt(1.0+(A*T)*(A*T))
if (2.0 * T1) < 1.0:
    T *= 365.25
    T1 *= 365.25
    unit = "days"
else:
    unit = "years"
print(f"Time on Earth: {2.0*T:013.3f} {unit}")
print(f"Time on board: {2.0*T1:013.3f} {unit}")
print(f"    Top speed: {V:0.11f} c")
# END
# REM  ---------------------------
# REM  APPEARED IN COMPUTERS IN
# REM  ASTRONOMY, SKY & TELESCOPE,
# REM  FEBRUARY 2002, PAGE 66
# REM  ---------------------------

