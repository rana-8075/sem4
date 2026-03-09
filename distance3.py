import math
x1=float(input("Enter X-coordinate of first point:"))
y1=float(input("Enter Y-coordinate of the first point:"))
x2=float(input("Enter X-coordinate of second point:"))
y2=float(input("Enter Y-coordinate of the second point:"))
distance=math.sqrt((x2-x1)**2+(y2-y1)**2)
print("Distance Between the two points is:",distance)
