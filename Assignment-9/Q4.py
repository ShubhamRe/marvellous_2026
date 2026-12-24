# Write a program which accepts one number and prints cube of that number.

#  Write a program which accepts one number and prints square or that number.
def getSquare(value):
    return value * value * value

def main():
    No = float(input("Enter number to calculate cube: "))
    Result = getSquare(No)
    print("Cube is: ", Result)

if __name__ == "__main__":
    main()