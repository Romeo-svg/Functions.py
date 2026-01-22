name=input("Enter name: ")
print(f"Hello {name}")

import math
radius, height=map(float,input("Enter Radius and Height: ").split())
area=math.pi*radius**2*height
print(f"Area is: {round(area,2)}")