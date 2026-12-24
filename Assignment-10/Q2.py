#  Write a program which accepts one number and prints sum of first N natural numbers.

def naturalSummation(value):
    Sum = 0
    for i in range(1, value+1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter number to get addition of natural numbers: "))
    Result = naturalSummation(No)
    print("Addition is :", Result)

if __name__ == "__main__":
    main()