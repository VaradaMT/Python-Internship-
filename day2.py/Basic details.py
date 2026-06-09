## Basic Details ##
name = "Varada"
age  = 20 
course = "AI/ML"
print(name,"," ,age, ",", course)

## Numbers add, substract , multiply ##
a= 10
b = 8
print("Addition of a and b is ", a+b)
print("Subtraction of a and b is ", a-b)
print("Multiplication of a and b is ", a*b)

## Checking even or odd ##
a = 10
if a%2 == 0:
    print("a is even")
else:
    print("a is odd")

## Finding the largest number ##
a =20
b = 22
if a>b:
    print(" a is the largest number")
else :
    print("b is the largest number")



## Taking input method ##
age = int(input("Enter your age: "))
print("Your are", age, "years old")

## Task 3 ##
a = int(input("Enter a number "))
if a>0:
    print("a is positive")
elif a<0:
    print("a is a negative number")
else:
    print("a is zero")

## Grade calculation ##
mark =int(input("Enter your mark out of 100: "))
if mark >= 90:
    print("Your grade is A")
elif 70 <= mark < 90:
    print("Your grade is B")    
else :
    print("Your grade is C")