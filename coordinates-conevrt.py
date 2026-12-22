
import math

print("1. Cartesian to Polar")
print("2. Polar to Cartesian")

ch = int(input("Enter choice: "))

if ch == 1:
    x = float(input("Enter x: "))
    y = float(input("Enter y: "))

    r = math.sqrt(x*x + y*y)
    theta = math.degrees(math.atan2(y, x))

    print("Polar Coordinates:", r, theta)

elif ch == 2:
    r = float(input("Enter radius: "))
    theta = float(input("Enter angle: "))

    x = r * math.cos(math.radians(theta))
    y = r * math.sin(math.radians(theta))

    print("Cartesian Coordinates:", x, y)

else:
    print("Invalid choice")
