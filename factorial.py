num =int(input("enter a number for factorial:"))
factorial =1
for i in range(1,num+1):
    factorial*=i
    print("factorial num is",factorial)