## 1-20 ## 
for x in range(1, 21):
    print(x)

## 1-20 even numbers ## 
for x in range(2, 21,2):
    print(x)


## Sum of N numbers ##
n =int(input("Enter a number: "))
sum = 0
for x in range(1, n+1):
    sum = sum + x
print("Sum of first n numbers is ", sum)


## Reverse 10 to 1 ##
for x in range(10, 0, -1):
    print(x)

    