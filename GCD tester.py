a=int(input())
b=int(input())
g=int(input())
i=g+1
check = False
while(i<=a and i<=b and check == False):
    if(a%i==0 and b%i==0):
        check = True
        break
    i=i+1
if(check==False and a%g==0 and b%g==0):
    print("yes")
else:
    print("no")

