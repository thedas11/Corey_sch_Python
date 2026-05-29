li = [9,1,8,2,7,3,6,4,5]
# here we are calling the sorted function and passing the list
# this doesn't change the original list, if we print the li it will give us the OG list

s_li = sorted(li)
print(s_li)

# another of sorting list is by 

ll = li.sort()

print(ll)

# output : None , if we store in a variable this li.sort() it gives none, 
# so we need to print the OG li
# this li.sort() sorts the list but return a None
# whereas sorted() function reaturn a new list of sorted list

# ------- xxxx --- 

# sorting a tuple

# by default tuple doesn't allow tuple.sort()

ti = (1,4,2,88,43,0,9,7)

# ti.sort()

# print(ti)
# AttributeError: 'tuple' object has no attribute 'sort'

s_ti = sorted(ti)

print(s_ti)

# ----- xxxxx-----

di ={'name':'soumalya','age':'27','course':'Python','os':'Win'}

s_di = sorted(di)

print(s_di)

# this return the sorted dictionary according to the key

# -------- xxxxxx --------

# sorting of objects

class Employee:
    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary
    def __repr__(self):
        return f"Employee('{self.name}', {self.age},{self.salary})"


e1 = Employee("soumalya", 27, 100000)
e2 = Employee("Neha", 22, 200000)
e3 = Employee("Mota", 29, 300000)

employees = [e1,e2,e3]

# s_employees = sorted(employees)

# print(s_employees)

# output: TypeError: '<' not supported between instances of 'Employee' and 'Employee'

# we cannot sort a list of objects by passing it into a function
# so we need to write a custom funtion and send it to the key paramater of the sorted()

def sort_emp(emp):
    return emp.age

s_employees = sorted(employees, key = sort_emp)

print(s_employees)

# output: based on name -> [Employee('Mota', 29,300000), Employee('Neha', 22,200000), Employee('soumalya', 27,100000)]

# we can sort on the bais of the reutn we use in the custom function, here
# it is returning sorted list according to the employee's name


# we have built in lib to sort list of objects

from operator import attrgetter

s_employees = sorted(employees, key = attrgetter('age'))

print(s_employees)

