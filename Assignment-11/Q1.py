# Write a program which accepts one number and checks whether it is prime or not.

def checkPrime(value):
    if value <= 1:
        return False
    else:
        Ans = True
        for i in range(2, int(value ** 0.5)+1):
            if value % i == 0:
                Ans = False
                break
        return Ans

def main():
    No = int(input("Enter to check :"))
    if checkPrime(No):
        print("It is prime number.")
    else:
        print("It is not prime number.")

if __name__ == "__main__":
    main()