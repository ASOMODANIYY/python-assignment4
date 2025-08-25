file = open('newFile.pdf', 'w')
file.write("Hello world, this is amazing\n")
file.write("Hello world, this is amazing\n")

# READIND FILE  
file = open('newFile.pdf', 'r')
data = file.read()
print(data)

# APPENDING CONTENT
file = open('newFile.pdf', 'a')
file.write("Invite Abdulsomod and Abu hamzah to my Nikkah")

# ERROR HANDLING 
try :
    file = open('newFile.pdf', 'r')
    content = file.read()
    print(content)
except FileNotFoundError
print ("FILE NOT FOUND")