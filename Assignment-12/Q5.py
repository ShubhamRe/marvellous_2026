def getReverse(val):
    Result = ''
    for i in range(val, 0, -1):
        Result += str(i) + " "
    return Result

def main():
    No1 = int(input("Enter first number: "))
    Result = getReverse(No1)
    print(Result)

if __name__ == "__main__":
    main()