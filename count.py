f = open("demo.txt", "w+")
f.write("Hii welcome to python\n")
f.write("thank you\n")
f.seek(0)
v = 0
li = 0
data = f.read()
ch = len(data)
words = len(data.split())
for i in data:
    if i == '\n':
        li = li + 1
if len(data) > 0:
    li = li + 1
for i in data:
    if i.isalpha():
        if i in ['A','E','I','O','U','a','e','i','o','u']:
            v = v + 1
print("No of characters:", ch)
print("No of lines:", li)
print("No of words:", words)
print("No of vowels:", v)
f.close()
