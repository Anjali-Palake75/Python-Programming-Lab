#File Handling
#Read File
file = open("/home/anjali/win/4th Sem IT/Python Practical/file1.txt", "w")
file.write("Practical No 10")
file.close()

#Write File

file = open("/home/anjali/win/4th Sem IT/Python Practical/file1.txt", "r")
data=file.read()
print(data)
file.close()

#Append data to file
file = open("/home/anjali/win/4th Sem IT/Python Practical/file1.txt", "a")
file.write("\n This is file handling practical")
file.close()