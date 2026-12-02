
#Loops are used to repeat a bloc of code multiple times.without writing the same code again and again.
#Ex: counting 1 to 10
#types of loops in python
#1. for loop
#while loop
for i in range(5):
    print("nihash")
#range(10)-10 times 
#for loop   used to iterate over sequences (list, tuple, dictionary, set, or string)

for i in range(10):
    print(i)

for i in range(1,11):
    if i % 2 == 0:
        print(i)

#for loop with if else combination 
i=1
if i==2:
    print("true")
else:
    
    print("false")        


for i in range (1,6):
    if i==3:
        print("true")
    else:
        print("false")

#break loop
for i in range(1,6):
    if i==3:
        break
    print(i)
#loop control statements : break ,continue
