import math

# Reading inputs
ab = int(input())
bc = int(input())

# Calculate the angle in radians using the arctan of (AB/BC)
# atan2 is used here as atan2(y, x) which corresponds to atan(y/x)
angle_rad = math.atan2(ab, bc)

# Convert radians to degrees
angle_deg = math.degrees(angle_rad)

# Round to the nearest integer and append the degree symbol
# The degree symbol can be represented by chr(176)
print(str(int(round(angle_deg))) + chr(176))
