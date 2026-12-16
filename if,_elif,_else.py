
# Use if, elif, and else

#Question 1: Positive or Negative
num=int(input("enter a number:"))
if num > 0:
  print("number is positive")
elif num < 0:
  print("number is negative")
else :
  print("number is zero")

#Question 2: Even or Odd
num=int(input("enter a number:"))
if num % 2==0:
  print("number is even")
elif num % 2 !=0:
  print("number is odd")
else:
  print("zero")

#Question 3: Voting Eligibility
age=int(input("enter your age : "))
if age >=18:
  print("you are eligible to vote")
elif age <18:
  print("you are not eligible to vote")
else :
  print("you are not eligible to vote")

#Question 4: Pass or Fail
marks=int(input("enter your marks : "))
if marks >=40:
  print("you have passed the exam")
elif marks <40:
  print("you have failed the exam")
else :
  print("you have failed the exam ")

#Question 5: Greater Than 100
num=int(input("enter the number: "))
if num >100:
  print("number is greater then 100")
elif num <100:
  print("number is less then 100")
else:
  print("number is equal to 100")

#Question 6: Password Check
password=str(input("enter a password"))
if password=="phython123":
  print("login successful")
else:
  print("wrong password")

#Question 7: Temperature Check
temp=int(input("enter the temperature: "))
if temp >=30 :
  print("It's hot")
else:
  print("It's cool")

#Question 8: Grade Calculator
marks=int(input("enter your markes: "))
if marks >=80:
  print("your grade is A ")
elif marks >=60 and marks< 80:
  print("your grade is B")
else :
  print("your grade is c")

#Question 9: Largest of Two Numbers
num1=int(input("enter number 1: "))
num2=int(input("enter number 2: "))
if num1 < num2:
  print("number two is greater")
elif num1 > num2:
  print("number one is greater")
else:
  print("bothe are equal")

#Question 10: Age Category
age=int(input("enter your age: "))
if age >=20:
  print("you are adult")
elif age <13:
  print("you are child")
else :
  print("you are teenage")

