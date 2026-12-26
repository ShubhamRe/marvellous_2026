from functools import reduce

getMinElement = lambda A, B : A if A < B else B

def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(getMinElement, Data)
    print("Min element is: ", Ans)

if __name__ == "__main__":
    main()