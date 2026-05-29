# # we will open a file and read it

# # f = open('test.txt', 'r')

# # # to writing on the file

# # f = open('test.txt', 'w')

# # # to reading and writing on this file

# # f = open('test.txt', 'r+')

# # ----------------------------- xxxxx ---------------

# # to read a context on the file

# f = open('test.txt','r')

# print(f.name)

# f.close() 


# # ----- xxxx ----

# # we can use context manager to open a file and don't have to worry about closing it
# print('with starts')
# with open('test.txt','r') as f:
#     file_content = f.read()
#     print(file_content)

# # 1. This is text file
# # 2. we will work on it
# # 3. third line
# # 4. fourth line
# # 5. fifth line
# # 6. sixth line
# # 7. seventh line
# # 8. eight line
# # 9. ninth line
# # 10.tenth line


# # if there are huge datasets in the file then
# # another method to read the contents of the file is
# # this will give us a list of all the contents in the file

# with open('test.txt','r') as f:
#     read_content = f.readlines()
#     print(read_content)
    
# # output : ['1. This is text file\n', '2. we will work on it\n', '3. third line\n', '4. fourth line\n', '5. fifth line\n', '6. sixth line\n', '7. seventh line\n', '8. eight line\n', '9. ninth line\n', '10.tenth line']

# # another method to print a single line, suppose from the first line

# with open('test.txt','r') as f:

#     read_content = f.readline()

#     print(read_content, end = '')

#     read_content = f.readline()

#     print(read_content)

# # output : 1. This is text file
# # 2. we will work on it

# # we can use for loop to print all the contents from the file also
# print('for loop starts')
# with open('test.txt', 'r') as f:

#     for line in f:
#         print(line)

# # to take a certain charecter in a file's content, we can pass aragument ot he read() and it will
# # only read that no. of characters

# with open('test.txt', 'r') as f:

#     size_to_count = 10
#     read_content = f.read(size_to_count)
#     print(read_content)

#     read_content = f.read(size_to_count)
#     print(read_content)
# # ---------- xxxxxxx ----------

# # if we want to write on file
# # this creates a new file called test2.txt and writing ' new file' in it
# with open ('test2.txt', 'w') as wf:
#     pass

#     wf.write('new file')


# # this is creating a new file and copying all the values from test.txt to test2.txt

# with open('test.txt','r') as f:
#     with open ('test2.txt','w') as wf:
#         for line in f:
#             wf.write(line)



# # with open ('test2.txt','w') as wf:
# #     wf.write('abc') this overrides the existing one and not append, to append use 'a'.


with open('test3.txt','w') as wf3:
    write_file = wf3.write('abc')
    write_file.write('abc')





