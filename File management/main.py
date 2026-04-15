file = open("data.txt", "r") #r=read mode
content = file.read() #reads everything inside the file and stores it in content
print(content)
file.close()

#We can also read one line at a time

file =open("data.txt","r")
line = file.readline()
print(line)
file.close()
#this only reads the first line 

#Reading all lines as a list
file =open("data.txt","r")
lines = file.readlines()
print(lines)
file.close()


