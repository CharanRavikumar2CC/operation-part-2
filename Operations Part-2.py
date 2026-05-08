#open in read mode
file= open('Codingal.txt','r')
print(file.read())
file.close()

#open in read mode and read first line
file= open('Codingal.txt','r')
print("\n read first 1 line")
print(file.readline())
file.close()

#open in read mode and read first lines
file= open('Codingal.txt','r')
print ("\n read first 3 lines")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

#open in read mode and loop through the lines of the file
file= open('Codingal.txt','r')
for line in file:
    print(line)
file.close()
