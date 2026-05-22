n=int(input("Enter a number"))
for i in range(1,n+1):
    for b in range(1,n-i):
       print(" ",end=" ")
    for j in range(i,i+i):
      print(j,end="")
    print()