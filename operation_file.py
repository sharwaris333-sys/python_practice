file = open("sample.txt","w") #open a file in a write mode
file.write("line1: Hello this is a file handling example.\n")
file.write("line2: Demonstrating readline() and readlines().\n")
file.write("line3: This is a third line.\n")
file.close()
print("File created and data written successfully.")

# 2.Reading entrie file using read()
file = open("sample.txt","r")
print("\nReading entire file using read():")
content = file.read()
print(content)
file.close()

# 3.Reading one line at a time using readline()
file= open("sample.txt","r")
print("\nReading file using reading files using readline():")
line1 = file.readline()
print("first lines:",line1.strip())
line2 = file.readline()
print("second line:",line2.strip())
line3 = file.readline()
print("Third lines:",line3.strip())
file.close() # strip() removes extra newlines

# reading a file using Readlines() method that return list of string
f=open("sample.txt","r")
print("\nReading a file using Readlines() method")
lines = f.readlines()
print(lines)
f.close

# 5.Appending to the file
file = open("sample.txt","a")
file.write("Line 4: this is added later using append mode.\n")
file.close()
print("\nData appended successfully")

#6.Reading final content
file = open("sample.txt","r")
print("\nFinal file content")
print(file.read())
file.close()

#7.simple useof readlines() using seek
print("\nusing seek() method ")
f = open("sample.txt","r")
lines1= f.readlines()
print("First read:",lines1)

f.seek(10,0)
lines2 = f.readlines()
print("second read:",lines2)

#8. tell() method
print("\nusing tell method()")
f = open("sample.txt","r")
print("Intial Position:",f.tell())
#read some character
f.read(5)
print("positioning after reading 5 charcters:",f.tell())
f.close()

#9. using both seek() and tell() method
print("\nusing both seek and tell method")
f = open("sample.txt","r")
print("Initial position:",f.tell())
f.seek(10,0)
print("position after seek (10,0):",f.tell())
data = f.read(5)
print("Data read:",data)
print("positioning after a reading a 5 characters:",f.tell())
f.close()