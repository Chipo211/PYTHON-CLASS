file =open("output.txt","w")
file.write("Hello Python\n")
file.write("File handling is useful")
file.close()

#Appending data to a file 
file =open("output.txt","a")
file.write("\nLearning step by step") # this adds new data without removing old data.
file.close()
#Closing ensures data is saved properly and no file corruption.


name =input("Enter student name: ")

file =open("students.txt","a")
file.write(name +"\n")
file.close()

#each time you run this , a new name is added and old data stays safe.

#USING WITH STATEMENT
file =open("data.txt","r")
content = file.read()
file.close()

#heres a cleaner way
with open("data.txt","r") as file:
    content = file.read()
print(content)

#writing a file using with
with open("output.txt","w") as file:
    file.write("Hello Python\n")
    file.write("Using with statement")

#once this block ends , the file is closed automatically.

#APPend mode with with
with open("output.txt","a") as file:
    file.write("\nLearning best practices")

