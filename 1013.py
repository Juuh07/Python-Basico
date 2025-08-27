#O maior
a, b, c = (input().split(" "))
a = int(a)
b = int(b)
c = int(c)

if (a>b>c):
    print(a,"é o maior")
if (b>a>c):
    print(b,"é o maior")
if(c>a>b):
    print(c,"é o maior")