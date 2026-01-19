list = ['nikesh', 'khanna', 10.9, False, 789]
print(list)

list1 = ['nikesh', '1nna', 10.9, False, 789]
print(list1)
print(type(list1))
print(len(list1))

list2 = [11,22,33,44,55,66,77,88,99]
print(list2)
print(type(list2))
print(len(list2))

list3 = list()
print(type(list3))

# INDEXING AND SLICING IN LISTS starting with 0th index
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
print(fruits[0])    # first element                                             
print(fruits[1])    # second element                             
print(fruits[2])   # 3rd element
print(fruits[3])   # 4th element
print(fruits[4])   # 5th element
print(fruits[5])   # 6th element

# extend function to add multiple elements at the end of the list
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
fruits.extend(['papaya', 'watermelon', 'pineapple'])
print(fruits)

fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
fruits1 = ['chikoo', 'pear', 'peach']
fruits.extend(fruits1)
print(fruits)

# copy function to create a copy of the list
ak = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
ak1=ak[:]
print(ak1)

# sort function to sort the list in ascending order
numbers = [55, 23, 78, 12, 9, 45 , 67]
numbers.sort()
print(numbers)
# if any one wants to in descending order then use reverse = True
numbers1 = [55, 23, 78, 12, 9, 45 , 67]
numbers1.sort(reverse = True)
print(numbers1)

# reverse function to reverse the list
n = [11,22,33,44,55,66,77,88,99]
n.reverse()
print(n)

#   stringcomprehension to create a new list by applying an expression to each element of an existing list
y = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi', 'maan', 'melon', 'berry']
z = [word for word in y if word.startswith("m")]
print(z)

y = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi', 'maan', 'melon', 'berry']
z = [word for word in y if word.startswith("m") and 'a' in word]
print(z)


# unpacking with condition
a = ["apple"]
n1 = a
print(n1)



# count function to count the number of elements in the list
print(fruits.count('mango'))  # count of 'mango' in the list
print(fruits.count('apple'))  # count of 'apple' in the list

# index function to find the index of an element in the list
fruits = ['kiwi' ,'apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
print(fruits.index('grapes'))  # index of 'grapes' in the list
print(fruits.index('kiwi', -1))    # index of 'kiwi' in the list

# insert function to insert an element at a specific index
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
fruits.insert(4,'watermelon') # inserting 'watermelon' at 4th index
fruits.insert(1,'papaya')  # inserting 'papaya' at 1st index
print(fruits)

#pop function to remove an element at a specific index
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
fruits.pop(2) 
print(fruits)

#  starting with last one so that indexing will be -1, -2, -3....
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
print(fruits[-6])  # last  element 
print(fruits[-5])  #  last second element
print(fruits[-4])  # last third element
print(fruits[-3]) # last fourth element
print(fruits[-2]) # last fifth element
print(fruits[-1]) # last sixth element

# SLICING IN LISTS
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
print(fruits[0:3])  # from 0th index to 2nd index
print(fruits[2:5])  # from 2nd index to 4th            
print(fruits[1:6])  # from 1st index to 5th index
print(fruits[:4])   # from starting to 3rd index
print(fruits[2:])   # from 2nd index to last index
print(fruits[:])    # from starting to last index
print(fruits[-4:-1]) # from -4th index to -2nd index
print(fruits[-6:-2]) # from -6th index to -3rd index
print(fruits[-3:])   # from -3rd index to last index
print(fruits[:-2])   # from starting to -3rd index
print(fruits[:])     # from starting to last index
print(fruits[::-1])  # reverse the list
print(fruits[::-2])  # reverse the list with step 2
print(fruits[::2])   # from starting to last index with step 2
print(fruits[1::2])  # from 1st index to last index with step 2
print(fruits[-1::-2]) # from last index to starting with step 2
print(fruits[-2::-2]) # from -2nd index to starting with step 2
print(fruits[-3::-2]) # from -3rd index to starting with step 2

# Methods in List
fruits = ['apple', 'banana', 'mango', 'grapes', 'orange', 'kiwi']
fruits.append('watermelon')  # adding element at last
print(fruits)
                                                                                                                
