import math
def volume_of_cylinder(radius,height):
    return math.pi*radius**2*height
Radius=float(input("Enter Radius: "))
Height=float(input("Enter Height: "))
volume=(volume_of_cylinder(Radius,Height))
print(f"Volume is: {round(volume,2)} cm")