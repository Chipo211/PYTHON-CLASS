try:
    a = int(input("Enter number: "))
    b = int(input("Enter divisor: "))
    print(a / b)

except ZeroDivisionError:
    print("You cannot divide by zero!")
    
#INVALID INPUT
try: #runs the code that might fail
    num = int(input("Enter a number: "))# if the user enters something lie "abc", python raises a ValueError
    print(num)
except ValueError: #this catches it and prevents the program from crashing 
    print("Please enter a valid number!")
    
#Multiple Exceptions 

try:
    x = int(input("Enter number: "))
    y = int(input("Enter divisor: "))
    print(x / y)

except ZeroDivisionError:
    print("Division by zero is not allowed")

except ValueError:
    print("Invalid input")
  
  #One except for multiple eeros 
    
try:
    x = int(input("Enter number: "))
    y = int(input("Enter divisor: "))
    print(x / y)

except ZeroDivisionError:
    print("Division by zero is not allowed")

except ValueError:
    print("Invalid input")
    
#Using Else

try:
    num = int("10")

except ValueError:
    print("Error")

else:
    print("Success! Value is:", num)
    
#Using finally
try:
    f = open("file.txt")

except FileNotFoundError:
    print("File not found")

finally:
    print("Closing program")
    
#Catch all eerors
try:
    x = 10 / 0

except Exception as e:
    print("Error occurred:", e)
  #as e stores the eeror message in variable e
  
#Raising your own exception
age = int(input("Enter age: "))

if age < 18:
    raise Exception("You must be 18+")


