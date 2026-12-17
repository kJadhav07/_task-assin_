
#Question 1 — Print Numbers
#Write a Python program using a for loop to print numbers from 1 to 20
for i in range(1,21):
    print(i)

#Question 2 — Even Numbers
#Write a program to print all even numbers between 1 and 50
for i in range(1,51):
  if i%2==0:
    print(i)

#Question 3 — Odd Numbers
#Write a program to print all odd numbers between 1 and 30.
for i in range(1,31):
  if i%2!=0:
    print(i)

#Question 4 — Greater Than 10 Given the list
#numbers = [5, 12, 8, 20, 15, 3, 25], use a for loop and comparison operator to print numbers greater than 10
numbers = [5, 12, 8, 20, 15, 3, 25]
for i in numbers:
  if i>10:
    print(i)

#Question 5 — Less Than 10
#Given numbers = [5, 12, 8, 20, 3, 7, 15], print all numbers less than 10.
numbers=[5, 12, 8, 20, 3, 7, 15]
for i in numbers:
  if i<10:
    print(i)

#Question 6 — Equal to 50
#Given numbers = [20, 50, 30, 10, 50, 70], use a for loop to find and print every number equal to 50.
numbers=[20, 50, 30, 10, 50, 70]
for i in numbers:
  if i ==50:
    print(i)

#Question 7 — Not Equal to 10
#Given numbers = [10, 20, 10, 30, 40, 10], print all numbers that are not equal to 10.
numbers=[10, 20, 10, 30, 40, 10]
for i in numbers:
  if i!=10:
    print(i)

#Question 8 — Passing Students Given marks = [35, 78, 42, 29, 90, 55, 38],
#a student passes if marks are >= 40.Create a new list called passed containing only passing marks.
marks=[35, 78, 42, 29, 90, 55, 38]
passed=[]
for i in marks:
  if i>=40:
    passed.append(i)
print(passed)

#Question 9 — Failed Students
#Using the same marks list, create a new list called failed containing marks less than 40.
marks=[35, 78, 42, 29, 90, 55, 38]
failed=[]
for i in marks:
  if i<40:
    failed.append(i)
print(failed)

#Question 10 — Create an Even Number List
#Given numbers = [11, 24, 35, 42, 53, 66, 71, 80], create a new list containing only even numbers.
numbers=[11, 24, 35, 42, 53, 66, 71, 80]
even_num=[]
for i in numbers:
  if i %2==0:
    even_num.append(i)
print(even_num)

#Question 11 — Create an Odd Number List
#Using the same numbers list, create a new list containing only the odd numbers.
numbers=[11, 24, 35, 42, 53, 66, 71, 80]
odd_num=[]
for i in numbers:
  if i%2 !=0:
    odd_num.append(i)
print(odd_num)

#Question 12 — Add Names to a List Start with
#students = []. Use append() to add: Amit, Rahul, Sneha, Priya, Neha. Finally, print the list
students=[]
names=["Amit", "Rahul", "Sneha", "Priya", "Neha"]
for i in names:
  students.append(i)
print(students)

#Question 13 — Find a Student Given students = ["Amit", "Rahul", "Sneha", "Priya", "Neha"],
#use a for loop and comparison operator to check whether "Sneha" exists. If found, print "Sneha is present".
students=["Amit", "Rahul", "Sneha", "Priya", "Neha"]
for i in students:
  if i=="Sneha":
    print("Sneha is present")

#Question 14 — Remove an Item Given fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"],
#remove "Mango" using remove() and print the updated list.
fruits=["Apple", "Banana", "Mango", "Orange", "Grapes"]
fruits.remove("Mango")
print(fruits)

#Question 15 — Insert an Item Given fruits = ["Apple", "Mango", "Orange"],
#insert "Banana" between Apple and Mango using insert().
fruits=["Apple", "Mango", "Orange"]
fruits.insert(1,"Banana")
print(fruits)

#Question 16 — Sort Numbers ,Given numbers = [45, 12, 89, 23, 7, 56, 34],
#use sort() to arrange the numbers in ascending order.
numbers=[45, 12, 89, 23, 7, 56, 34]
numbers.sort()
print(numbers)

#Question 17 — Reverse a List Given numbers = [1, 2, 3, 4, 5, 6],
#use reverse() to reverse the list. Expected result: [6, 5, 4, 3, 2, 1]
numbers=[1,2,3,4,5,6]
numbers.reverse()
print(numbers)

#Question 18 — Count an Item Given numbers = [10, 20, 10, 30, 10, 40, 20, 10],
#use count() to find how many times 10 appears
numbers=[10, 20, 10, 30, 10, 40, 20, 10]
numbers.count(10)

#Question 19 — Find Numbers Between 10 and 30 Given numbers = [5, 12, 25, 35, 18, 40, 30, 8],
#create a new list containing numbers between 10 and 30,
#including 10 and 30. Expected output: [12, 25, 18, 30]
numbers=[5, 12, 25, 35, 18, 40, 30, 8]
new=[]
for i in numbers:
  if i>=10 and i<=30:
    new.append(i)
print(new)

#Question 20 — Student Marks Analysis Given marks = [35, 67, 82, 45, 29, 91, 55, 38, 76]:
#(1) create a passed list for marks >= 40; (2) create a failed list for marks < 40;
#(3) print both; (4) sort the passed list; (5) print the sorted passed list
marks=[35, 67, 82, 45, 29, 91, 55, 38, 76]
passed=[]
failed=[]
for i in marks:
  if i >=40:
    passed.append(i)
  if i <=40:
    failed.append(i)
print(passed)
print(failed)
passed.sort()
print(passed)

#
