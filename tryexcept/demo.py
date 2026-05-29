try:
    f = open('test_try.txt')
    var = bad_var
except FileNotFoundError:
   print("file not found")

except Exception:
    print('not defined')

# so we need to specifically name the exception so that it can catches the specifc errors only.
# or we can give Exception as e

# try:
#     f = open('test_try.txt')
#     # var = bad_var
#     if f.name == 'test_try.txt':
#         raise Exception
# except Exception as e:
#     print('not found')

# else:
#     pass 
# # finally gets executed no matter what the try runs or gets an error
# finally:
#     print("closing this program")
    
# we can raise exception also from a try block