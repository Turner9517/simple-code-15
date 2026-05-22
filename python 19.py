import cmath
a=int(input("Enter a number"))
b=int(input("Enter a number"))

for num in range(a,b):
    length=len(str(num))
    sum=0
    temp=num
    while(temp>0):
        digit=temp%10
        sum+=digit**3
        temp//=10
    if(sum==num):
        print(num,"Armstring",end=" ")
    
