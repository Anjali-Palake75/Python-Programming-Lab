#String data type
name=input("Enter Your Name:")
year=input("Enter Year:")
branch=input("Enter Your Branch:")

print("My name is ",name,"and I am studing in the",year,"of the",branch)

#Float Data Type
print("Hotel bill calculation")

tea_price=10.0
coffee_price=20.0
coldCoffee_price=30.0

tea_qnt=float(input("Enter No.of Teas:"))
coffee_qnt=float(input("Enter No.of Coffee:"))
coldcoffee_qnt=float(input("Enter No.of Cold Coffee:"))

total=(tea_qnt*tea_price)+(coffee_qnt*coffee_price)+(coldcoffee_qnt*coldCoffee_price)
print("Total Amount to Pay:Rs ",total)

#Int data Type
print("Student Marks Program")
s1=int(input("Enter marks of subject 1:"))
s2=int(input("Enter marks of subject 2:"))
s3=int(input("Enter marks of subject 3:"))
s4=int(input("Enter marks of subject 4:"))
s5=int(input("Enter marks of subject 5:"))

total=s1+s2+s3+s4+s5
avg=total//5
print("Total Marks:",total)
print("Average Marks:",avg)


#Boolean Data Type

print("Student Login")

username=input("Enter Username:")
password=input("Enter Password:")

is_valid=False
if username=="Admin" and password=="Pass@123":
    is_valid=True
if is_valid:
    print("Login Successful")
else:
    print("Login Denied")


#Operators
#Arithmetic
a=int(input("Enter A="))
b=int(input("Enter B="))
print("ADD=",a+b)
print("SUB=",a-b)
print("MUL=",a*b)
print("DIV=",a/b)
print("MOD=",a%b)
print("FLOOR=",a//b)
print("POWER=",a**b)



#Relational
x=int(input("Enter X="))
y=int(input("Enter Y="))
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
print(x==y)
print(x!=y)




#Assignment
r=10
print(r)
r+=5
print(r)
r-=3
print(r)
r*=3
print(r)
r/=2
print(r)

#Bitwise
A=int(input("Enter A="))
B=int(input("Enter B="))
print(A|B)
print(A&B)
print(A^B)
print(~A)
print(A>>B)
print(A<<B)

#Membership 
l=[1,2,3,4,5]
print(1 in l)
print(2 not in l)

# #Identity
a=10
b=20
print(a is b)
print(a is not b)



#Logical
a=10
b=20
if a>b and a<b:
    print("A is Greater")
else:
    print("B is Greater")

