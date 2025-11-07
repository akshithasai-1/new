#count the vowels
#for count we have to take one temp variable =0 for count purpose bcoz it will start from 0
'''c=0
for i in "CHEDAM Akshitha Sai":
    if (i in ("AEIOUaeiou")):
        print(i)
        c+=1
print(c)'''

x=(input("Enter the number"))
x1=""
for i in x:
    x1=i+x1
if(x==x1):
    print("palindrome")
else:
    print("not a palindrome")

x="sai"
x1=""
for i in x:
    x1=i+x1
if(x==x1):
    print("palindrome")
else:
    print("not a palindrome")