import math

a=float(input("enter the a:"))
b=float(input("enter the b:"))
c=float(input("enter the c:"))

d=b**2-4*a*c

#find the roots
if d>=0:
    x1=(-b+math.squrt(d))/(2*a)
    x2=(-b-math.sqrt(d))/(2*a)
    print("the quatratic roots are:",x1,x2)
    
else:
    e=-b/(2*a)
    g=1/(2*a)
    print("two complex roots:")
    print(f"x1={e}+{g}i")
    print(f"x2={e}-{g}i")
        