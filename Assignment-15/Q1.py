# Write a lambda function using map() which accepts a list of numbers and returns list of square of each numbers.

getElementsSquare = lambda no: no ** 2

def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = list(map(getElementsSquare, Data))
    print("Squared list: ", Ans)

if __name__ == "__main__":
    main()