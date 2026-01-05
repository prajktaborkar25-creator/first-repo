#sum of two numbers
a=5
b=7
sum=a+b
print(sum)

#sum & message
a=10
b=15
result=a+b
print(f"sum of {a} & {b}is {result}")

#accept two numbers & print sum
a=int(input("enter value of a:"))
b=int(input("enter value of b:"))
result=a+b
print(f"sum of {a} & {b}is {result}")

#read text from user
name=input("enter name:")
age=int(input("enter age"))
print(f"hello{name},you are{age}year old")

#length and width of a rectangle as double
length=float(input("enter length:"))
width=float(input("enter width:"))
are=length*width
perimeter=2*(length+width)
print("Area=",are,"sq units")
print("perimeter=",perimeter,"units")

#compounded interest
principle=float(input("enter principle amount:"))
rate=float(input("enter rate of interest:"))
time=int(input("enter time in years"))
compound_interest=principle*pow((1+rate/100),time-principle)
print("compound interest=")