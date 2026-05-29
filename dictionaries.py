students = {'name':'Soumalya', 'age':25, 'courses':['Maths','Science']}

print(students)

# if we print a key taht doesn't exist then we will get error as keyError

# print(students['phone'])

# if we use get() in a dictionarie and try to acces a non existing key then we will get None as o/p or any other argument that we pass

print(students.get('name'))

print(students.get('phone'))
print(students.get('phone', 'Not Found'))

# now if we want to update a string we can use update() method to modifty/update thre whole string

students.update({'name':'Soumalya Das', 'age':26,'phone':'8888-0008'})

print(students)

# we can delete a key or use pop() method to remove and value from key and return that value

age = students.pop('age')

print(students)
print(age)
