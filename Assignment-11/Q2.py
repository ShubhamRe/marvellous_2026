# Write a program which accepts one number and prints count of digits in that number.

def getLength(val):
    return len(str(val))

def main():
    No = int(input("Enter number: "))
    count = getLength(No)
    print(count)

if __name__ == "__main__":
    main()