# Ek empty list banao aur appenduse karke 5 fruits add karo. List display karo.

#fruits = []
#fruits.append('mango')
#fruits.append('banana')
#fruits.append('apple')
#fruits.append('grape')
#fruits.append('pinaaplle')
#print(fruits)

#extend() use karke [40, 50, 60] ko existing list mein add karo aur final list print karo
#numbers = [10, 20, 30]
#number = [40,50,60]
#numbers.extend(number)
#print(type(numbers))

#students = ['rrjj','hsdh','jdjjd']
#student = ['jhfjsd','hdhh','kjhf']
#students.extend(student)
#print(students)

#insert() method use karke 25 ko index 2 par add karo.
#numbers = [10, 20, 30, 40, 50]
#numbers.insert(2,25)
#print(numbers)

#remove() method use karke "Priya" ko list se remove karo aur updated list print karo
#students = ["Rahul", "Amit", "Priya", "Rohit", "Neha"]
#students.remove("Priya")
#print(students)

#pop() methods pop() method use karke index 2 wala element remove karo aur updated list print karo
#numbers = [10, 20, 30, 40, 50]
#numbers.pop(2)
#print(numbers)


#clear() method use karke list ke saare elements remove karo aur updated list print karo.
#colors = ["Red", "Green", "Blue", "Yellow"]
#colors.clear()
#print(colors)

#index() method use karke "Mango" ka index find karo aur print karo.
#fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
#print(fruits.index("Mango"))


#count() method use karke check karo ki 10 list mein kitni baar hai
#numbers = [10, 20, 10, 30, 10, 40, 20]
#print(numbers.count(10))



#sort() method use karke numbers ko ascending order (smallest to largest) mein arrange karo aur updated list print karo.
#numbers = [50, 10, 40, 20, 30]
#numbers.sort()
#print(numbers)

#Is list ko alphabetical order (A to Z) mein arrange karo aur updated list print karo
#students = ["Rahul", "Priya", "Amit", "Neha", "Rohit"]
#students.sort()
#print(students)

#Is list ke elements ka order ulta (reverse order) kar do aur updated list print karo.
#numbers = [10, 20, 30, 40, 50]
#numbers.reverse()
#print(numbers)

#Is list ki ek independent copy banao. Us copied list mein "Orange" add karo.

#Finally, dono lists print karo aur verify karo ki original list change nahi hui hai.

#fruits = ["Apple", "Banana", "Mango"]
#fruit = fruits.copy()
#fruit.append("Orange")
#print(fruit)
#print(fruits)


#List mein "Mumbai" ki position find karo aur us position ko print karo
#cities = ["Indore", "Delhi", "Mumbai", "Pune", "Bhopal"]
#print(cities.index("Mumbai"))

#Check karo ki "Python" is list mein kitni baar present hai aur result print karo.
#languages = ["Python", "Java", "JavaScript", "Python", "C++", "Python", "Java"]
#print(languages.count("Python"))


#List mein ek naya animal "Elephant" add karo, bina existing elements ko remove ya replace kiye.
#animals = ["Dog", "Cat", "Lion", "Tiger"]
#animals.append("Elephant")
#print(animals)


#Dono lists ke saare elements ko ek hi list mein combine karo aur final list print karo.
#numbers = [10, 20, 30]
#new_numbers = [40, 50, 60]
#numbers.extend(new_numbers)
#print(numbers)

#List ke end se last element remove karo aur updated list print karo.
'''numbers = [10, 20, 30, 40, 50]
numbers.pop(4)
print(numbers)'''


#List ke sabhi numbers ko largest se smallest order mein arrange karo aur updated list print karo.
'''marks = [45, 80, 65, 90, 55]
marks.sort(reverse=True)
print(marks)'''

#List mein "Amit" ko "Vikas" se replace karo aur updated list print karo.'
#names = ["Rahul", "Amit", "Priya", "Neha"]
#names[1] = "Vikas"
#print(names)

#a = [10, 20, 30]
#b = a

#a[1] = 99

#print(a)
#print(b)


#slicing
#Is list se slicing use karke [20, 30, 40] print karo.
#numbers = [10, 20, 30, 40, 50, 60]
#print(numbers[1:4])

# Your code here 
#Is baar slicing mein start ya end mein se ek value chhodkar try karo
#numbers = [10, 20, 30, 40, 50, 60]
#print(numbers[1:2:1])

#question tha last 3 elements print karna.
#numbers = [10, 20, 30, 40, 50, 60]
#print(numbers[-3:])

#Ab list ke elements ko reverse order mein print karo, slicing ka use karke
#numbers = [10, 20, 30, 40, 50, 60]
#numbers.reverse()
#print(numbers)

#numbers = [10, 20, 30, 40, 50, 60]
#print(numbers[1:6:2])

#fruits1 = ["Apple", "Mango"]
#fruits2 = ["Banana", "Orange"]
#fruits3 = fruits1 + fruits2
#print(fruits3)


#languages = ["JavaScript", "Python", "Java", "C++"]
#print("Python" in languages)
#print("Python" not in languages)

#numbers = [10, 20, 30, 40, 50]
#del numbers  [2]
#print(numbers)

numbers = [10, 20, 30, 40, 50, 60]
del numbers[:]
print(numbers)


