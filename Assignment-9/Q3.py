#  Write a program which accepts one number and prints square or that number.
def getSquare(value):
    return value * value

def main():
    No = float(input("Enter number to calculate square: "))
    Result = getSquare(No)
    print("Square is: ", Result)

if __name__ == "__main__":
    main()