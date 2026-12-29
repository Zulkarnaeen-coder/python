import os

with open("science.txt","r") as f:
    for l in f:
        print(l.strip())

print()

with open("math.txt","r") as f:
    for i in f:
        word = i.split()
        print(len(word),"--->",i.strip())

        
