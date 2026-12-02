#File handling in Python is used to create, read, write, update and delete files.
#File handling  is used to store data permenantly
#open() used to oppen a file 
#"w" mode is used to write data 
#"r" mode is used to read data
#"a" mode usde to add data to file
#

# File Handling - Write mode

file = open("sample.txt", "w")

file.write("Hello Python")
file.close()

print("File created successfully")

# Read mode - reads file data
file = open("sample.txt", "r")
data = file.read()
print(data)
file.close()

# Append mode - adds new data without deleting old data

file = open("sample.txt", "a")

file.write("\nWelcome to Python")

file.close()

print("Data added successfully")

#Exception Handling is used to handle runtime errors without stopping the program unexpectedly.

#Simple ga: Program lo errors vachinappudu program crash avvakunda handle cheyadaniki use chestham.

# try and except

try:
    a = 10
    b = 0
    print(a / b)
except:
    print("Something went wrong")

try:
    a = 10
    b = 0

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

try:  # Starts try block
    num = int(input("Enter a number: "))  # Takes input and converts to integer

    print(num)  # Prints the number

except ValueError:  # Handles invalid input
    print("Please enter numbers only")  # Displays error message

try:  # Starts try block
    print("Hello Python")  # Executes this statement

except:  # Handles an error if one occurs
    print("Error occurred")  # Displays error message

finally:  # Executes at the end
    print("Program completed")  # Displays completion message

#A module is a Python file that contains reusable functions, variables and classes.
#Simple ga cheppalante, already ready ga unna code ni vere Python file lo use cheskovachu

#string Methods help us change,search, or format text easily
#upper() - converts all characters to uppercase
#lower() - converts all characters to lowercase
#strip() - removes whitespace from the beginning and end of a string
#replace() - replaces a specified phrase with another specified phrase
#split() - splits a string into a list
#count() - returns the number of times a specified value occurs in a string
#find() - searches the string for a specified value and returns the position of where it was found

#text= "Nihash"
#print(text.upper())

text=input("Enter your name:").upper()
print(text)
text2=input("Enter your name:").strip()
print(text2)
text3="nihash pathan"
print(text3.replace("pathan","cricketer"))

text4="nihash pathan rahul kranthi"
print=(text4.split())

text5="nihash pathan rahul kranthi"
print(text5.count("a"))


x=
