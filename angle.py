# The equation for the angle between two points is:

# Angle = atan2(y₂ - y₁, x₂ - x₁)

# Where:

# Point 1 is (x₁, y₁)
# Point 2 is (x₂, y₂)

import math

def calculate_angle(p1, p2):
    return math.atan2(p2[1] - p1[1], p2[0] - p1[0])

# Example usage:
angle = calculate_angle((0, 0), (1, 1))
print(angle)  # Output: 0.7853981633974483 radians (45 degrees)

# Why atan2 instead of atan?

# atan2(y, x) handles all four quadrants correctly
# atan(y/x) only works in certain cases and can give wrong result