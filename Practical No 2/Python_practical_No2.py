#Control Statements
#If statement

name=input("Enter Your name:")
if name=="Anjali":
    print("My name is ",name)


#If else statement

num=int(input("Enter Number:"))
if num%2==0:
    print("Number is EVEN:",num)
else:
    print("Number is ODD:",num)

#if else ladder Statement
print("Student result Program")
s1=int(input("Enter marks of subject 1:"))
s2=int(input("Enter marks of subject 2:"))
s3=int(input("Enter marks of subject 3:"))
s4=int(input("Enter marks of subject 4:"))
s5=int(input("Enter marks of subject 5:"))
total=s1+s2+s3+s4+s5
avg=total//5
print("Total Marks:",total)
print("Average Marks:",avg)

if avg>=75 and avg<=100:
    print("Grade:Destinction")
elif avg>=60 and avg<75:
    print("Grade:First Class")
elif avg>=50 and avg<60:
    print("Grade:Second Class")
elif avg>=35 and avg<50:
    print("Grade:Pass")
else:
    print("Fail")

#Match Case statement

week=int(input("Select day of week:"))
match week:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case 4:
        print("Wednesday")
    case 5:
        print("Thursday")
    case 6:
        print("Friday")
    case 7:
        print("Saturday")
    case _:
        print("Enter the days between 1 to 7")

   
