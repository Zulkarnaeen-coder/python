import os
science_nt = [
    "Planets orbit the Sun",
    "The Moon causes tides",
    "Light is faster than sound",
    "Plants convert sunlight to food"
]
math_nt =[
    "Triangles have three sides",
    "Pi is 3.14",
    "Area equals length times width",
    "Prime numbers divide only by one"
]

with open("science.txt","w") as f:
    for i in science_nt:
        f.writelines(i + "\n")


with open("math.txt","w") as f:
    for i in math_nt:
        f.writelines(i + "\n")


with open("science.txt","r") as f:
    for l in f:
        print(l.strip())

print()


with open("math.txt","r") as f:
    for i in f:
        print(i.strip())


with open("math.txt","r") as f:
    for i in f:
        word = i.split()
        print(len(word),"--->",i.strip())

print()

with open("science.txt","r") as f:
    for i in f:
        word = i.split()
        print(len(word),"--->",i.strip())


cont = ""

with open("math.txt","r") as f:
    for i in f:
        cont += i.strip() + "\n "

with open("science.txt", "r") as f:
    for i in f:
        cont += i.strip() + "\n "

print(cont)

if os.path.exists("merged.txt"):
    print("File already exists")
    os.remove("merged.txt")
else :
    print("File does not exist,creating file")
    os.open("merged.txt",os.O_CREAT | os.O_WRONLY)

with open("all_notees","w") as f:
    for i in cont:
        f.writelines(i)

with open("all_notees","r") as f:
    a = f.read()
    print(a)
