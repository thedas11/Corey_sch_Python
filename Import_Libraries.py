
# --- Import Starts --- -------------------------------------------------------------------------

# import my_import

# # this means we are importing the whole module and can use the attributes by '.'

# print(my_import.test)

# print(my_import.search_index())


#     import my_import
# ModuleNotFoundError: No module named 'my_import' this happened because I have 
# transferred the my_module into another directory and sys cannot find it in the list of directories

import sys
sys.path.append("D:\\Corey Sch\\New folder")  
print(sys.path)

import my_import

print (my_import.test)