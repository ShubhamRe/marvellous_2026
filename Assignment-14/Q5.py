checkEven = lambda N : N % 2 == 0

def main():
    No = int(input("Enter number: "))
    Ans = checkEven(No)
    print(Ans)

if __name__ == "__main__":
    main()