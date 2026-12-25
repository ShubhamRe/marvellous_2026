# Write a program which accepts number and prints reverse of that number.

def getReverse(val):
    rev = 0
    while val > 0:
        rem = val % 10
        rev = rev * 10 + rem
        val //=  10
    return rev

def main():
    No =  int(input("Enter number: "))
    Ans = getReverse(No)
    print("Reverse is: ",Ans)

if __name__ == "__main__":
    main()