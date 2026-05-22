a=int(input("Enter a number"))
b=int(input("Enter a number"))
x=0
y=1
print(x)
print(y)
for i in range(a,b+1):
    print(x+y)
    temp=x
    x=y
    y=temp+y

