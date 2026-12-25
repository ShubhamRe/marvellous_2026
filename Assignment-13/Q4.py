# Write a program which accepts one number and prints equivalent.

def convertBinary(n):
    orig = n
    b = ''

    while n > 0:
        b = str(n % 2) + b
        n //= 2

    b = b if b else '0'
    return b

def main():
    No = int(input("Enter number: "))
    Result = convertBinary(No)
    print("Binary is: ", Result)

if __name__ == "__main__":
    main()