
#Question 1: Positive, Negative or Zero
#Take a number and determine whether it is positive, negative, or zero.
num=int(input("enter a number:"))
if num>0:
    print("positive number")
elif num==0:
    print("zero")
else:
    print("negative number")

#Question 2: Largest of Three Numbers
#Take three numbers and find the largest number using if-elif-else.
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
if num1>=num2 and num1>=num3:
    print("number one is largest")
elif num2>=num1 and num2>=num3:
    print("number two is largest")
elif num3>num1 and num3>2 :
    print("number three is largest")
else :
  print("all are equal")

#Question 3: Smallest of Three Numbers
#Take three numbers and find the smallest number.
no1=int(input("enter first number:"))
no2=int(input("enter second number:"))
no3=int(input("enter third number:"))
if no1<=no2 and no1<=no3:
    print("the first number is smallest")
elif no2<=no1 and no2<=no3:
    print("the second number is smallest")
elif no3<=no1 and no3<=no2:
    print("the third number is smallest")
else:
    print("all are equal")

#Question 4: Number Classification
#Positive Even, Positive Odd, Negative Even, Negative Odd, or Zero
num=int(input("enter a number"))
if num %2==0 and num>0:
  print("number is even positive")
elif num %2 !=0 and num>0:
  print("number is odd positive")
elif num %2==0 and num<0:
  print("number is even negative")
elif num %2 !=0 and num<0:
  print("number is odd negative")
else:
  print("number is zero")

#Question 5: Marks and Grade
#Take marks and display: 90–100 → A+, 80–89 → A, 70–79 → B, 60–69 → C, 40–59 → D, Below 40 → Fail.
marks=int(input("enter marks:"))
if marks >=90 and marks <= 100:
  print("your grade is A+")
elif marks>=80 and marks <90:
  print("your grade is A ")
elif marks >=70 and marks <80:
  print("your grade is B")
elif marks >=60 and marks <70:
  print("your grade is C")
elif marks >=40 and marks <60:
  print("your grade is D")
elif marks <40:
  print("your grade is Fail")

#Question 6: Login System ,Ask for username and password.
#If both are correct, display Login Successful; otherwise display Invalid Username or Password.
username=(input("enter username"))
password=int(input("enter password"))
if username=="admin" and password==1234:
  print("login successful")
else:
  print("invalid username or password")

#Question 7: Discount Calculator,Take shopping amount.
#Give 20% discount for 10,000 or above, 10% for 5,000–9,999, and no discount below 5,000. Display the final amount.
amount=int(input("enter amount: "))
if amount >=10000:
  discount=amount*0.20
elif amount >=5000:
  discount=amount*0.10
else:
  discount=0
final_amount=amount-discount
print("discount amount:",discount)
print("final amount: ",final_amount)

#Question 8: Admission Eligibility
#A student is eligible if marks ≥ 60 AND age ≥ 18. Check and display the result.
marks=int(input("enter marks: "))
age=int(input("enter your age: "))
if marks>=60 and age>=18:
  print("you are eligiblle for admission")
else:
  print("you are not eligible for admission")

#Question 9: Employee Bonus
#An employee receives a bonus if experience ≥ 5 years AND salary < 50,000
salary=int(input("enter your salary: "))
experience=int(input("enter your experience: "))
if salary<50000 and experience>=5:
  print("you are eligible for bonus")
else:
  print("you are not eligible for bonus")

#Question 10: Driving Eligibility, Take age and whether the person has a valid license (yes/no).
# Allow driving only when age is at least 18 and the license is yes.
age=int(input("enter your age: "))
licence=input("enter your licence status: ")
if age>=18 and licence=="yes":
  print("you are eligible for driving")
else:
  print("you are not eligible for driving")

#Question 11: ATM Withdrawal
#Ask for account balance and withdrawal amount. The amount must be greater than 0 and must not exceed the balance
# If valid, display the remaining balance
balance=int(input("enter account balance: "))
withdraw=int(input("enter withdrawal amount: "))
if withdraw <=0:
  print("invalid withdrawal amount")
elif withdraw >balance:
  print("insufficient balance")
else:
  remaining_balance=balance-withdraw
  print("withdrawal successful")
  print("remaining balance: ",remaining_balance)

#Question 12: Movie Ticket Pricing
#Take age and calculate: Below 5 → Free, 5–12 → 100, 13–59 → 200, 60+ → 120.
age=int(input("enter your age:"))
if age<5:
  print("movie ticket is free")
elif age>=5 and age <=12:
  print("price of movie ticket is 100")
elif age >=13 and age <=59:
  print("price of movie ticket is 200")
elif age >=60:
  print("price of movie ticket is 120")

#Question 13: Electricity Bill
#Calculate: First 100 units → 5/unit, 101–200 → 7/unit, Above 200 → 10/unit. Display the total bill.
unit=int(input("enter number of units: "))
if unit <=100:
  bill=unit*5
elif unit >=101 and unit <=200:
  bill=(100*5)+(unit-100)*7
elif unit >200:
  bill=(100*5)+(100*7)+(unit-200)*10
print("total_bill:",bill)

#Question 14: Simple ATM,Ask the user to select: 1. Check Balance, 2. Deposit, 3. Withdraw.
#Perform the selected operation using if-elif-else.
number=int(input("enter your choice: "))
if number==1:
  print("check balance")
  balance=int(input("enter your balance: "))
  print("your balance is: ",balance)
  print("thank you")
elif number==2:
  print("deposit")
  deposit=int(input("enter amount to deposit: "))
  print("your balance is: ",deposit)
  print("thank you")
elif number==3:
  print("withdraw")
  withdraw=int(input("enter amount to withdraw: "))
  print("your balance is: ",withdraw)
  print("thank you")
else:
  print("invalid choice")
  print("thank you")

#Question 15: Online Shopping ,Take product price and membership status.
# If the customer is a member and purchase is above 5,000, give a 20% discount.
price=int(input("enter the price: "))
membership=(input("enter yes/no: "))
if price>5000 and membership=="yes":
  discount=price*0.20
  print("your price:",price)
  print("your discount is:",discount)
else:
  print("your price:",price)
  print("you are not eligible for discount")

#Question 16: Leap Year Checker
#Write a program to determine whether a given year is a leap year.
year=int(input("enter year: "))
if year%4==0 and year%100!=0 or year%400==0:
  print("leap year")
else:
  print("not a leap year")

#Question 17: Triangle Validator
#Take three sides and check whether they can form a triangle
t1=int(input("enter first side: "))
t2=int(input("enter second side: "))
t3=int(input("enter third side: "))
if t1+t2>t3 and t2+t3>t1 and t3+t1>t2:
  print("triangle is valid")
else:
  print("triangle is not valid")

#Question 18: Triangle Type
#Take three sides and determine whether the triangle is Equilateral, Isosceles, or Scalene.
s1=int(input("enter first side: "))
s2=int(input("enter second side: "))
s3=int(input("enter third side: "))
if s1==s2==s3:
  print("equilateral triangle")
elif s1==s2 or s2==s3 or s1==s3:
  print("isosceles triangle")
elif s1!=s2!=s3:
  print("scalene triangle")

#Question 19: Password Strength, Ask for a password. Check whether it has at least 8 characters,
# a number, and uppercase/lowercase characters. Display whether it is Strong or Weak.
password=input("enter password: ")
if len(password)>=8 and any(char.isdigit() for char in password) and any(char.isupper() for char in password) and any(char.islower() for char in password):
  print("strong password")
else:
  print("weak password")

#Question 20: Mini Result System
#Take marks for Python, SQL, and Statistics.
#Calculate average: ≥80 → Excellent, ≥60 → Good, ≥40 → Pass, otherwise Fail
marks=int(input("enter marks: "))
if marks >=80 and marks <= 100:
  print("marks are excellent")
elif marks>=60 and marks <80:
  print("marks are good ")
elif marks >=40 and marks <60:
  print("you are pass")
else :
  print("you are fail")

