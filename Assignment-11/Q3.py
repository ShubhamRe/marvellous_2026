# Write a program which accepts one number and prints count of digits in that number

def getAddition(val):
    Sum = 0
    for i in str(val):
        Sum += int(i)
    return Sum


def main():
    No = int(input("Entrt number: "))
    Ans = getAddition(No)
    print("Addition is: ", Ans)

if __name__ == "__main__":
    main()