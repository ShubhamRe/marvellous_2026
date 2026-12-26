checkDivisible = lambda N:  N % 5 == 0

def main():
    No = int(input("Enter number: "))
    Ans = checkDivisible(No)
    print(Ans)

if __name__ == "__main__":
    main()