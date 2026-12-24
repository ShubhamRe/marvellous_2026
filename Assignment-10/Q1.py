''' Write a program which accepts one number and print multiplication table of that
Input: 4
Output: 4 8 12 16 20 24 28 32 36 40 '''


def getTable(value):
    Result = ''
    for i in range(1, 11):
        Ans = value * i
        Result += str(Ans) + " "
    return Result

def main():
    No = int(input("Enter number to get multiplication table: "))
    print("Table is: ", getTable(No))

if __name__ == "__main__":
    main()