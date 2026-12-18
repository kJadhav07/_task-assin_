# Indexing, Slicing & List Methods(list[start:stop:step])

#.1 Positive and negative indexing Given numbers = [10, 20, 30, 40, 50, 60, 70]
num=[10, 20, 30, 40, 50, 60, 70]
#print the third element from the beginning
print(num[2])

#third from the end
print(num[-3])

#the middle element
print(num[3])

#the second-last and fourth elements as a new list,
print(num[3::2])

#elements at indexes 1, 3 and 5 without a loop
print(num[:6:2])

#2.Given data = [5, 10, 15, 20, 25, 30, 35, 40 ]
data = [5, 10, 15, 20, 25, 30, 35, 40]
#write slices to reverse the list,
print(data[-1::-1])

#extract [10, 15, 20, 25]
print(data[1:5:1])

#take every second element starting at index 1
print(data[::2])

# get the last four elements in reverse
print(data[-1:-5:-1])

#reverse the list while excluding the original first and last elements
print(data[-2:0:-1])

#3. Predict the output Without running the code, predict each output and explain the slicing rules:
a = [1, 2, 3, 4, 5, 6]
print(a[-2])
print(a[-5:-1])
print(a[::2])
print(a[::-2])
print(a[4:1:-1])

#4.Modify a list using slicing Start with values = [10, 20, 30, 40, 50, 60].
  #delete indexes 1 through 3 using slicing; reverse the list using slice assignment;
#explain how slice assignment can change list length.
values = [10, 20, 30, 40, 50, 60]
# Replace 20 and 30 with [200, 300, 400]
values[1:3] = [200, 300, 400]
print(values)

#Replace the last two elements with 999
values[-2:] = [999]
print(values)

#Delete indexes 1 through 3
del values[1:4]
print(values)

# Reverse the list using slice assignment
values[:] = values[::-1]
print(values)

#5. Repeated values and indexes Given items = [10, 20, 10, 30, 10, 40]
items = [10, 20, 10, 30, 10, 40]

#find the first index of 10
print(items.index(10))

#the last index of 10 without a loop
print(len(items) - 1 - items[::-1].index(10))

#count occurrences of 10
print(items.count(10))

#replace only the second occurrence of 10 with 99
items[items.index(10, 1)] = 99
print(items)

#explain why index(10) returns only one index.
##--->The index() method always returns the position of the first occurrence of the specified value

#6. append() vs extend() Start with a = [1, 2, 3] and b = [4, 5]
#Using separate copies of a, append b
a = [1, 2, 3]
b = [4, 5]
a.append(b)
print(a)

#extend with b
a = [1, 2, 3]
b = [4, 5]
a.extend(b)
print(a)

# append the string 'Python'
a.append('Python')
print(a)

#extend with that string
a.extend('Python')
print(a)

#7. insert() and unusual indexes Given fruits = ['apple', 'banana', 'mango'],
#Predict the final list and explain out-of-range behavior.
fruits = ['apple', 'banana', 'mango']
#insert orange at index 1
fruits.insert(1, "orange")
print(fruits)

#grapes at index -1
fruits.insert(-1, "grapes")
print(fruits)

#kiwi at an index much larger than the list length
fruits.insert(100, "kiwi")
print(fruits)

#pear at index -10S
fruits.insert(-10, "pear")
print(fruits)

#8. remove() vs pop() vs del Given nums = [10, 20, 30, 20, 40, 50]
nums = [10, 20, 30, 20, 40, 50]
# remove the first 20
nums.remove(20)
print(nums)

# remove the element at index 2 and store it
a = nums.pop(2)
print(a)

# delete the last two elements with del
del nums[-2:]
print(nums)

#explain what happens if remove(100) is used
nums.remove(100)
print(nums)

#pop() is called on an empty list.
empty=[]
empty.pop()

# sort() vs sorted() Given marks = [45, 12, 89, 34, 67, 12] then sort and reverse using list methods.
#Explain why marks = marks.sort() is a mistake.
marks = [45, 12, 89, 34, 67, 12]

#sort ascending
marks.sort()
print(marks)

#sort descending
marks.sort(reverse=True)
print(marks)

#create a sorted copy without changing the original
sorted_marks = sorted(marks)
print(sorted_marks)

#sort in descending order
sorted_marks = sorted(marks, reverse=True)
print(sorted_marks)

#Explain why marks = sorted_marks() is a mistake
marks = sorted_marks
print(marks)

#10. reverse(), count() and index() Given data = [3, 7, 3, 9, 3, 7, 11], count 3 and 7,
# find the first index of 7, reverse the list in place, find the index of 3 after reversing,
#and compare data.reverse() with data[::-1]
data = [3, 7, 3, 9, 3, 7, 11]

# count 3 and 7
print(data.count(3))
print(data.count(7))

# find the first index of 7
print(data.index(7))

# reverse the list in place
data.reverse()
print(data)

#find the index of 3 after reversing
print(data.index(3))

#compare data.reverse() with data[::-1]
data.reverse()
print(data)
print(data[::-1])

#11. The clear() trap Predict the values of a, b and c after each line. Then run a.clear() and predict again:

# a = [1, 2, 3] b = a c = a.copy() a.append(4) b.remove(2) c.append(5) Explain references and copying.
a = [1, 2, 3]
b = a
c = a.copy()
print(a)
print(b)
print(c)
a.append(4)
print(a)
print(b)
print(c)
b.remove(2)
print(a)
print(b)
print(c)
c.append(5)
print(a)
print(b)
print(c)

#12. Remove duplicates but preserve order Given values = [1, 2, 2, 3, 4, 3, 5, 1, 6, 5],
#create a new list of unique values in original order. Do not use set(). Try using append() and count() or index().
values = [1, 2, 2, 3, 4, 3, 5, 1, 6, 5]
unique_values = []
for i in values:
    if i not in unique_values:
        unique_values.append(i)
print(unique_values)

#13. Move zeros to the end Given numbers = [0, 5, 0, 3, 8, 0, 2], produce [5, 3, 8, 2, 0, 0, 0]
# while preserving the order of nonzero values. Try once with a new list and once by modifying the original list
numbers = [0, 5, 0, 3, 8, 0, 2]
new_list = []
for i in numbers:
    if i != 0:
        new_list.append(i)
for i in numbers:
    if i == 0:
        new_list.append(i)
print(new_list)

#modifying the original list
numbers = [0, 5, 0, 3, 8, 0, 2]
for i in numbers:
    if i == 0:
        numbers.remove(i)
        numbers.append(i)
print(numbers)

#14. Second-largest distinct number Given numbers = [10, 25, 25, 8, 40, 40, 15], find the second-largest distinct value (25).
#Do not use max() twice or set(). Handle duplicates correctly.
numbers = [10, 25, 25, 8, 40, 40, 15]
unique_no = []
for i in numbers:
    if i not in unique_no:
        unique_no.append(i)
unique_no.sort()
print(unique_no[-2])

#5. Rotate a list Given numbers = [1, 2, 3, 4, 5, 6], rotate two positions right, then rotate the result three positions left.
#Solve with slicing and with pop() plus insert(). Make it work when the rotation count exceeds the list length
numbers = [1, 2, 3, 4, 5, 6]

# rotate two positions right
numbers = numbers[-2:] + numbers[:-2]
print(numbers)

#rotate the result three positions left
numbers = numbers[3:] + numbers[:3]
print(numbers)

#Solve with slicing and with pop() plus insert()
numbers = [1, 2, 3, 4, 5, 6]
k = 2
k = k % len(numbers)

for i in range(k):
    x = numbers.pop()
    numbers.insert(0, x)

print('two rotation =',numbers)

#
k = 3
k = k % len(numbers)

for i in range(k):
    x = numbers.pop(0)
    numbers.append(x)

print("three rotation =",numbers)

#16. Nested list indexing Given data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]],
, change 60 to 600, append [100, 110, 120]
# as a new inner list, and compare append([1, 2]) with extend([1, 2])
data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

#print 50
print(data[1][1])

#print the last element of the first inner list
print(data[0][-1])

#print 80 using negative indexing
print(data[2][-2])

#change 60 to 600
data[1][2]=600
print(data)

#append [100, 110, 120] as a new inner list
data.append([100, 110, 120])
print(data)

#compare append([1, 2]) with extend([1, 2])
a=[[10, 20, 30], [40, 50, 600], [70, 80, 90], [100, 110, 120]]
a.append([1, 2])
print("appended list:",a)

#extend([1, 2])
b=[[10, 20, 30], [40, 50, 600], [70, 80, 90], [100, 110, 120]]
b.extend([1, 2])
print("extended list:",b)

#17. Filtering and list comprehension Given numbers = [12, 5, 18, 7, 20, 3, 14, 9]
numbers = [12, 5, 18, 7, 20, 3, 14, 9]

#create lists of values greater than 10;
greater_than_10 = [i for i in numbers if i > 10]
print(greater_than_10)

#even values greater than 10
even_greater_than_10 = [i for i in greater_than_10 if i % 2 == 0]
print(even_greater_than_10)

#values divisible by 3 but not 2
divisible_by_3_not_2 = [i for i in numbers if i % 3 == 0 and i % 2 != 0]
print(divisible_by_3_not_2)

#values greater than 5 in reverse order
greater_than_5 = [i for i in numbers if i > 5]
print(greater_than_5[::-1])

#18. The mutation trap Predict the output and explain why elements may be skipped:
nums = [1, 2, 3, 4, 5]
for n in nums:
  if n % 2 == 0:
   nums.remove(n)
print(nums)
#Write a corrected solution that removes every even number
nums = [1, 2, 3, 4, 5]
for n in nums[:]:
    if n % 2 == 0:
        nums.remove(n)
print(nums)

#19. Merge, sort and deduplicate Given a = [9, 2, 5, 2, 8] and b = [3, 9, 1, 5, 7]
a = [9, 2, 5, 2, 8]
b = [3, 9, 1, 5, 7]

#combine using extend()
a.extend(b)
print(a)

#sort using sort()
a.sort()
print(a)

#remove duplicates without using set()
for i in a:
    if a.count(i) > 1:
        a.remove(i)
print(a)

