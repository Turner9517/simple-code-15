mylist=[]
mylist1=input("Enter a number: ")
mylist2=input("enter a number: ")
mylist3=input("enter a number: ")
mylist.append(mylist1)
mylist.append(mylist2)
mylist.append(mylist3)
copy_mylist=mylist.copy()
if(copy_mylist==mylist):
    print("Pallindrome")
else:
    print("Not pallindrome")