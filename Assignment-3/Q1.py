def Multiplication(No1, No2):
    Result = 0
    Result = No1 * No2
    return Result

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))
    Ans = Multiplication(value1, value2)
    print("Answer is: ", Ans)

if __name__ == "__main__":
    main()