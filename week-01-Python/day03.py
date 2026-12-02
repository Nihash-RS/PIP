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

#Set in python - Unordered collection without duplicates using{}
#Set Operaitions - add, remove, discard, pop, clear, union, intersection, difference

my_set = {10, 20, 20,30,40, 40, 50}
#it does not allow duplicate values and it is unordered
print(my_set)
my_set.add(60) #- adds an element unorderly
print(my_set)   

my_set.remove(20) #if the element is not present it will give an error
my_set.remove(70) #error
my_set.discard(70) #if the element is not present it will not give an error
#my_set.clear() #to remove all the elements from the set

a= {1, 2 ,3}
b = {2,3,4}
print(a.union(b))
#c=a.union(b)
 
c=a.intersection(b)
print(c) #returns the common elements in both sets

c=a.difference(b)
print(c) #returns the elements present in a but not in b

#Dictionary in python - key valur pairs ,mutable,undprdered
#Example: {"name":"Nihash"}
#"key" is the name , "Value is the "Nihash" 
 
dict1 = {"name": "Nihash",
          "age": 25,
          "city": "New York"}
print(dict1)
#dict1["name"] #accessing the value using key
#dict1["age"] = 30 #changing the value of a key
#dict1["phone"]="767676767" #adding a new key value pair

dict1.pop("age") #removes the key value pair with the specified key
dict1.popitem() #removes the last inserted key value pair
dict1.clear() #removes all the key value pairs from the dictionary

print(dict1.keys()) #returns a list of all the keys in the dictionary