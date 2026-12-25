#  Write a program which accepts one number and prints its factors.

def getFactors(val):
    result = []
    for i in range(val, 0, -1):
        if val % i == 0:
            result.append(i)
    return result

def main():
    No = int(input("Enter number: "))
    Ans = getFactors(No)
    print("The factors are: ", Ans)

if __name__ == "__main__":
    main()