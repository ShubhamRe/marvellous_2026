from functools import reduce


getElementsAddition = lambda A, B : A + B


def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(getElementsAddition, Data)
    print("Addition of elements: ", Ans)

if __name__ == "__main__":
    main()