courses = ["Maths","Science","History"]

print(courses)

# to add element in the end of the list

courses.append('arts')
print(courses)

# to add element in the starting of the list

courses.insert(0,'Arts')
print(courses)

# loop in a list

courses = ['Maths','Physics','Scienc','CompSci']
# to print the index no. in a list use enumerate method

for index, item in enumerate(courses):
    print(index, item)

# tuples

cs_courses = ('Maths', 'History','Science','Design')

# cs_courses.append('Arts')  
# no attribute append

# print(cs_courses)

cs_courses[0] = 'English'

print(cs_courses)
# TypeError: 'tuple' object does not support item assignment

