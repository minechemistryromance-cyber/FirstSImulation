import math


#  The equation for the absolute distance between two points is:

# Distance = √[(x₂ - x₁)² + (y₂ - y₁)²]

def calculate_distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

# Example usage:
distance = calculate_distance((0, 0), (3, 4))
print(distance)  # Output: 5.0