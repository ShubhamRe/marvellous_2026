# Write a program which accepts one number and prints factorial of that number.

def getFactorial(value):
    Sum = 1
    for i in range(value, 1, -1):
        Sum = Sum * i

    return Sum

def main():
    No = int(input("Enter number to get factorial: "))
    Result = getFactorial(No)
    print("Factorial is: ", Result)

if __name__ == "__main__":
    main()