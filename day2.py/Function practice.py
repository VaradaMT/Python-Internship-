##Function to add 2 numbers ##
def add(a, b):
    result= a+ b
    print(result)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
add(a, b)

## Prime number check ##
def is_prime(n):
    if n <=1 :
        return False 
    for i in range (2, n-1):
        if n % i==0:
            return False
    return True
num = int(input("Enter a number: "))
if is_prime(num):
    print("Prime number")
else:
    print("Not a prime number")




    ##Checking factorial of a number ##

    def factorial(n):

        if n <0:
            print("Factorial is not defined for negative nubers")
            return
        
        fact = 1

        
        for i in range(1, n+1):
                fact = fact * i

        print("Factorial of", n, "is", fact)

    num = int(input("Enter a number: "))
    factorial(num)
