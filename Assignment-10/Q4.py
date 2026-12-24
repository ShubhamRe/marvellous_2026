# Write a program which accepts one number and prints all even number till that number.

def getEvenNumbers(value):
    Result = ''
    for num in range(1, value+1):
        if num % 2 == 0:
            Result += str(num) + " "

    return Result

def main():
    No = int(input("Enter number to get all even numbers: "))
    Ans = getEvenNumbers(No)
    print("Even numbers from 0 to {0} are: {1}".format(No, Ans))


if __name__ == "__main__":
    main()