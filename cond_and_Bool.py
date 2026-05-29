# 'is' is used to compare if two objects/ variables are in the same ID of the memory

a = [1,2,3]
b= [1,2,3]

if a == b:
    print('True')

print(id(a))

print(id(b)) 

# this will have different id

# if we assign

b = a

# then b will have same ID as a

print(id(a))
print(id(b))  

c = 2
if a is b:
    print("both are stored in same ID")

if a is c:
    print("both are stored in same ID")
