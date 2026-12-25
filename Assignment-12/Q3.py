#  Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def operation(A, B):
    print("Addition is :", A + B)
    print("subtraction is :", A - B)
    print("multiplication is :", A * B)
    print("division is :", A / B)

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    operation(No1, No2)

if __name__ == "__main__":
    main()