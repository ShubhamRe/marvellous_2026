getMult = lambda A, B: A * B

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = getMult(No1, No2)
    print("Multiplication is: ", Ans)

if __name__ == "__main__":
    main()