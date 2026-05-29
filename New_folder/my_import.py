print("imported succesfull")

test = "ABC"

def search_index(to_search,target):
    for index, value in enumerate(to_search):
        if value == target:
            return index
    
    return -1


