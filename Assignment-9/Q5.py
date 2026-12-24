# Write a program which accepts one number and checks whether it is divisible by 3 and 5

def checkDivision(value):
    if ((value % 3 == 0) and (value % 5 == 0)):
        return True
    else:
        return False

def main():
    No = int(input("Enter number to check if divisible by 3 and 5: "))
    if (checkDivision(No)):
        print("Entered number is divisible by 3 and 5.")
    else:
        print("Entered number is not divisible by 3 and 5.")

if __name__ == "__main__":
    main()