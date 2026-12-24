# Write a program which contains one function ChkGreater( ) that accepts two numbers and prints the greater number.

def ChkGreater(value1, value2):
    if value1 > value2:
        return value1
    else:
        return value2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Result = ChkGreater(No1, No2)
    print("{0} is greater".format(Result))

if __name__ == "__main__":
    main()