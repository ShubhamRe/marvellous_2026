def getNumbers(val):
    Result = ''
    for i in range(1, val +1):
        Result += str(i) + " "
    return Result

def main():
    No1 = int(input("Enter first number: "))
    Result = getNumbers(No1)
    print(Result)

if __name__ == "__main__":
    main()