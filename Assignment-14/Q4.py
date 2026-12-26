getMin = lambda A, B : A if A < B else B

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = getMin(No1, No2)
    print("Minimum number is: ", Ans)

if __name__ == "__main__":
    main()