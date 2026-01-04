y= int(input("enter x : "))
Result = []
x=y
while(x>=1):
    rem = x%2
    x=int(x/2)
    Result.append(rem)
    
Result.reverse()
print(Result)