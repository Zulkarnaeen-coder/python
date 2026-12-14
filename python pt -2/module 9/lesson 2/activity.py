file = open("a.txt", "r")
n = int(input("Enter the number of lines you want to write in the file: "))
fl = file.read(n)
print(fl)
file.close()


file = open("a.txt", "r")
m = file.readlines()
file.close()

for i in range(len(m)):
    print("line", i+1, "-->", m[i].strip())



word = input("Enter the word you want to Filter in the file: ")
file = open("a.txt","r")

for line in file:
    if line.startswith(word):
        print(f"Skip--->{line.strip()}")

    else :
        print(f"keep ---> {line.strip()}")
file.close()


file = open("a.txt", "r")
l = file.readlines()
file.close()

file = open("outputfile.txt","w")
for i in range(0,len(l),2):
    file.write(l[i])

file.close()