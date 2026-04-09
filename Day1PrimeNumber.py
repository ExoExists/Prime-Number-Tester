import math

def primeNumberChecker():
    while True:
        isPrimeNumber=True
        number=int(input("Enter a number to check if it is a prime number: "))
        for i in range(2,number):
            check=number%i
            print(check)
            if check==0:
                isPrimeNumber=False
        if isPrimeNumber:
            print(str(number) + " is a prime number")
        elif not isPrimeNumber:
            print(str(number) + " is not a prime number")


primeNumberChecker()