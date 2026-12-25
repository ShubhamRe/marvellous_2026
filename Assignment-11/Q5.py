# Write a program which accepts one number and checks whether it is palindrome or not
def checkPalindrome(val):
    rev = 0
    input = val
    while val > 0:
        rem = val % 10
        rev = rev * 10 + rem
        val //=  10

    return rev

def main():
    No =  int(input("Enter number to check palindrome: "))
    Ans = checkPalindrome(No)
    if Ans == No:
        print("The number is palindrome.")
    else:
        print("The number is not palindrome.")

if __name__ == "__main__":
    main()