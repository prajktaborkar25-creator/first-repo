import math
s1=float(input("enter side 1:"))
s2=float(input("enter side 2"))
s3=float(input("enter side 3"))
s=(s1+s2+s3)/2
area = math.sqrt(s*(s-s1)*(s-s2)*(s-s3))
print("Area:",round(area,3),"sq units")