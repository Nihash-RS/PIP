#Tuples are used to store multiple items in a single variable.
#A tuple is a collection which is ordered and unchangeable.
#Tuples are written with round brackets*

mytuple=("apple", "banana", "cherry")
#         0         1         2
print(mytuple)

#Tuples can also be created without the parentheses:
mytuple = "apple", "banana", "cherry"
print(mytuple)

t1=(10, 20, 30,40,40)
print(t1[0])
#t1[0]=100 # cannot be changed 

#print(t1.count(40)) #count the number of times 40 appears in the tuple
#print(t1.index(30)) #returns the index of the first occurrence of 30 in the tuple
#print(t1())
#print(len(t1)) #to find the length of the tuple

#Set in python - Unordered collection without duplicates uding{}
#Set Operaitions - add, remove, discard, pop, clear, union, intersection, difference

my_set = {10, 20, 20,30,40, 40, 50}
#it does not allow duplicate values and it is unordered
print(my_set)
my_set.add(60)
print(my_set)   
