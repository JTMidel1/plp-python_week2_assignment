'''
Assignment on List
Create an empty list called my_list.
Append the following elements to my_list: 10, 20, 30, 40.
Insert the value 15 at the second position in the list.
Extend my_list with another list: [50, 60, 70].
Remove the last element from my_list.
Sort my_list in ascending order.
Find and print the index of the value 30 in my_list.'''

my_list = []                         #Empty list creation
my_list.append(10)                   #Starting the append with 10
my_list.append(20)
my_list.append(30)
my_list.append(40)                   #Ending the append with 40

my_list.insert(1, 15)                #Inserting 15 at the second position
print(my_list)
my_list.extend([50, 60, 70])         #Extending the list with another list
my_list.pop()                        #Removing the last element   
my_list.sort()                       #Sorting the list in ascending order  
print(my_list)                       
print(my_list.index(30))             #Finding and printing the index of the value 30 in the list

