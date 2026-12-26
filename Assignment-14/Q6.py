checkOdd = lambda N : N % 2 != 0

def main():
    No = int(input("Enter number: "))
    Ans = checkOdd(No)
    print(Ans)

if __name__ == "__main__":
    main()