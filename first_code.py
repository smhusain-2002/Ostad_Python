import sys

print ("Hello World")


my_list = [1,2,3,4,5,6,7,8,9]
my_tuple = (1,2,3,4,5,6,7,8,9)

print (my_list)
print (my_tuple)


list_size = sys.getsizeof(my_list)
list_tuple = sys.getsizeof(my_tuple)

print ("Size of list: ", list_size)
print ("Size of tuple: ", list_tuple)
