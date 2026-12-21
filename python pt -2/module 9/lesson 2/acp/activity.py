file = open("notes.txt","r")
print("Sample file 'notes.txt' created.")


file_read = file.read(40)
print(file_read)
file.close()


file = open("notes.txt","r")
lines = file.readlines()
file.close()

for i in range(len(lines)):
    print("line",i +1,"-->",lines[i].strip())


word = input("Enter the word you want to Filter in the file:")
file = open("notes.txt","r")
for i in file:
    if i.startswith(word):
        print(f"Skip--->{i.strip()}")

    else:
        print(f"Keep--->{i.strip()}")

file.close()


file = open("notes.txt","r")
lines = file.readlines()
file.close()


file = open("organized-notes.txt","w")
for i in range(0,len(lines),2):
    file.write(lines[i])

file.close()



file = open("organized-notes.txt","r")
cont = file.read()
print(cont)
file.close()